<template>
  <div class="homeview_container">
    <div class="center_container">
      <div class="box">
        <div class="func_desc">
          <i class="el-icon-microphone"></i>
          Speech Recognition Results
        </div>
        <div v-if="!currentText" style="color: gray">No Content</div>
        <div class="asr_content">{{ currentText }}</div>
        <div class="single_part_bottom_bar">
          <el-button icon="el-icon-delete" :disabled="!currentText" @click="clearASRContent">
            Clear Text
          </el-button>
        </div>
      </div>
      <div class="box" style="border-left: none;">
        <div class="func_desc">
          <i class="el-icon-s-custom"></i>
          AI Answer
        </div>
        <LoadingIcon v-show="show_ai_thinking_effect"/>
        <div class="ai_result_content">{{ ai_result }}</div>
        <div class="single_part_bottom_bar">
          <el-button icon="el-icon-thumb" @click="askCurrentText" :disabled="!isGetAnswerAvailable">
            Ask AI
          </el-button>
        </div>
      </div>
    </div>
    <div class="title_function_bar">
      <el-button
          type="success"
          @click="startCopilot" v-show="state==='end'" :loading="copilot_starting"
          :disabled="copilot_starting">Start Copilot
      </el-button>
      <el-button
          :loading="copilot_stopping"
          @click="userStopCopilot" v-show="state==='ing'">Stop Copilot
      </el-button>
      <MyTimer ref="MyTimer"/>
    </div>
  </div>
</template>

<script>
import LoadingIcon from "@/components/LoadingIcon.vue";
import MyTimer from "@/components/MyTimer.vue";
import * as SpeechSDK from "microsoft-cognitiveservices-speech-sdk";
import config_util from "../utils/config_util";

export default {
  name: 'HomeView',
  components: { LoadingIcon, MyTimer },
  data() {
    return {
      currentText: "",
      state: "end", // 'end' or 'ing'
      ai_result: null,
      copilot_starting: false,
      copilot_stopping: false,
      show_ai_thinking_effect: false,
      popStyle: {},
    }
  },
  computed: {
    isDevMode() {
      return (process.env.NODE_ENV === 'development')
    },
    isGetAnswerAvailable() {
      return !!this.currentText;
    }
  },
  async mounted() {
    console.log("mounted");
  },
  methods: {
    async askCurrentText() {
      let content = this.currentText;
      this.ai_result = "";
      this.show_ai_thinking_effect = true;

      const gpt_system_prompt = config_util.gpt_system_prompt();
      content = gpt_system_prompt + "\n" + content;

      try {
        const hf_api_key = localStorage.getItem("hf_token"); // Hugging Face Token

        if (!hf_api_key) {
          throw new Error("You should setup a Hugging Face API Token!");
        }

        const response = await fetch('https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3', {
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${hf_api_key}`,
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            inputs: content,
            parameters: { max_new_tokens: 300 }
          })
        });

        if (!response.ok) {
          throw new Error("Failed to fetch from Hugging Face API");
        }

        const result = await response.json();
        this.ai_result = result[0]?.generated_text || "No response";

      } catch (e) {
        this.ai_result = "" + e;
      } finally {
        this.show_ai_thinking_effect = false;
      }
    },

    clearASRContent() {
      this.currentText = "";
    },

    async startCopilot() {
      this.copilot_starting = true;
      const token = localStorage.getItem("azure_token");
      const region = config_util.azure_region();
      const language = config_util.azure_language();

      try {
        if (!token) {
          throw new Error("You should setup Azure token");
        }
        if (!region) {
          throw new Error("You should setup Azure region");
        }

        const speechConfig = SpeechSDK.SpeechConfig.fromSubscription(token, region);
        speechConfig.speechRecognitionLanguage = language;
        const audioConfig = SpeechSDK.AudioConfig.fromDefaultMicrophoneInput();
        this.recognizer = new SpeechSDK.SpeechRecognizer(speechConfig, audioConfig);

      } catch (e) {
        this.currentText = e;
        this.copilot_starting = false;
        return;
      }

      const recognizer = this.recognizer;
      const sdk = SpeechSDK;

      recognizer.recognized = (sender, event) => {
        if (sdk.ResultReason.RecognizedSpeech === event.result.reason && event.result.text.length > 0) {
          const text = event.result.text;
          this.currentText += "\n" + text;
        } else if (sdk.ResultReason.NoMatch === event.result.reason) {
          console.log("Speech could not be recognized");
        }
      };

      recognizer.startContinuousRecognitionAsync(
        () => {
          this.copilot_starting = false;
          this.state = "ing";
          this.$refs.MyTimer.start();
          console.log("Recognition started");
        },
        (err) => {
          this.copilot_starting = false;
          this.currentText = "Start Failed:" + err;
          console.error("Recognition start failed", err);
        }
      );
    },

    userStopCopilot() {
      this.copilot_stopping = true;
      this.recognizer.stopContinuousRecognitionAsync(() => {
        console.log("Stopped");
        this.copilot_stopping = false;
        this.state = "end";
        this.$refs.MyTimer.stop();
      }, (err) => {
        console.log("Error:", err);
      });
    }
  }
}

const demo_text = `
Hello, thank you for coming for the interview. Please introduce yourself.

I'm John, currently an undergraduate student majoring in Data Science at HK University. I am in the top 10% of my class, specializing in deep learning and proficient in web development. Additionally, I have contributed to several well-known open-source projects as mentioned in my resume.

Alright, let me ask you a machine learning question.

Sure, go ahead.

Can you explain the Hidden Markov Model?
`;

async function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
</script>

<style scoped>
.homeview_container {
  display: flex;
  flex-direction: column;
}
.title_function_bar {
  margin-top: 10px;
  text-align: center;
  margin-bottom: 10px;
}
.center_container {
  flex-grow: 1;
  display: flex;
  height: calc(100vh - 150px);
}
.box {
  flex: 1;
  border: 1px lightgray solid;
  padding: 10px;
  white-space: pre-wrap;
  display: flex;
  flex-direction: column;
}
.asr_content {
  overflow-y: auto;
  flex-grow: 1;
}
.func_desc {
  text-align: center;
}
.single_part_bottom_bar {
  display: flex;
}
.single_part_bottom_bar > .el-button {
  flex-grow: 1;
}
.ai_result_content {
  overflow-y: auto;
  flex-grow: 1;
}
.popup-tag {
  position: absolute;
  display: none;
  background-color: #785448d4;
  color: white;
  padding: 5px;
  font-size: 15px;
  font-weight: bold;
  text-decoration: underline;
  cursor: pointer;
  -webkit-filter: drop-shadow(0 1px 10px rgba(113, 158, 206, 0.8));
}
.error_msg {
  color: red;
  text-align: center;
}
</style>
