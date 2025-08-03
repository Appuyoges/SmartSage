<template>
  <div>

    <h1>Hugging Face</h1>
    <div class="desc_text">
      To use AI features, you need a free API Token from 
      <a :href="huggingface_url" target="_blank">Hugging Face</a>.
    </div>

    <el-input placeholder="hf_xxx" v-model="hf_token" @change="onKeyChange('hf_token')">
      <template slot="prepend">API Token:</template>
    </el-input>

    <div class="separator">
      <div class="desc_text">Model Selection:</div>
      <el-radio-group v-model="hf_model" @change="onKeyChange('hf_model')">
        <el-radio label="mistralai/Mistral-7B-Instruct-v0.2">Mistral 7B</el-radio>
        <el-radio label="tiiuae/falcon-7b-instruct">Falcon 7B</el-radio>
        <el-radio label="HuggingFaceH4/zephyr-7b-beta">Zephyr 7B</el-radio>
      </el-radio-group>
    </div>

    <div class="separator">
      <div class="desc_text">System Prompt:</div>
      <el-input type="textarea" placeholder="Customize the AI's behavior here" :rows="5"
                v-model="gpt_system_prompt" @change="onKeyChange('gpt_system_prompt')"/>
    </div>

    <h1>Azure Speech Recognition</h1>
    <div class="desc_text">
      We use Microsoft Azure's speech recognition service. You can apply for a free Azure token by referring to
      <a :href="azure_application_url" target="_blank">this tutorial</a>.
    </div>

    <el-input placeholder="Input Your Azure Speech Resource Token (KEY 1)" v-model="azure_token"
              @change="onKeyChange('azure_token')">
      <template slot="prepend">Azure Token:</template>
    </el-input>

    <div class="separator"></div>

    <el-input placeholder="e.g. eastasia" v-model="azure_region" @change="onKeyChange('azure_region')">
      <template slot="prepend">Location/Region:</template>
    </el-input>

    <div class="separator"></div>

    <el-input placeholder="e.g. en-US" v-model="azure_language" @change="onKeyChange('azure_language')">
      <template slot="prepend">Recognition Language:</template>
    </el-input>

    <div class="desc_text">
      Example: <span style="color: gray">zh-CN</span> for Chinese.
      See <a :href="full_language_codec_url" target="_blank">full list here</a>.
    </div>

  </div>
</template>

<script>
import config_util from "../utils/config_util";

export default {
  name: 'SettingsPage',
  data() {
    return {
      hf_token: "",
      hf_model: "mistralai/Mistral-7B-Instruct-v0.2",
      gpt_system_prompt: "",
      azure_token: "",
      azure_region: "",
      azure_language: "",
      huggingface_url: "https://huggingface.co/settings/tokens",
      github_url: "https://github.com/interview-copilot/Interview-Copilot",
      azure_application_url: "https://github.com/interview-copilot/Interview-Copilot/blob/main/docs/azure_speech_service_tutorial.md",
      full_language_codec_url: "https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=stt#speech-to-text"
    }
  },
  mounted() {
    this.hf_token = localStorage.getItem("hf_token") || "";
    this.hf_model = localStorage.getItem("hf_model") || "mistralai/Mistral-7B-Instruct-v0.2";
    this.gpt_system_prompt = config_util.gpt_system_prompt();
    this.azure_token = localStorage.getItem("azure_token") || "";
    this.azure_region = config_util.azure_region();
    this.azure_language = config_util.azure_language();
  },
  methods: {
    onKeyChange(key_name) {
      console.log("setItem", key_name, this[key_name]);
      localStorage.setItem(key_name, this[key_name]);
    }
  }
}
</script>

<style scoped>
.separator {
  margin-top: 15px;
}
.desc_text {
  color: gray;
  font-size: small;
  margin-bottom: 5px;
}
</style>
