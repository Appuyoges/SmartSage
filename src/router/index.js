import Vue from 'vue'
import VueRouter from 'vue-router'
import HomeView from '../views/HomeView.vue'

Vue.use(VueRouter)

const routes = [
    {
        path: '/',
        name: 'home',
        component: HomeView
    },
    {
        path: '/setting',
        name: 'setting',
        component: () => import('../views/Setting.vue')
    },
    {
        path: '/resumepilot',   // 👈 NEW route for ResumePilot
        name: 'resumepilot',
        component: () => import('../views/ResumePilot.vue')
    },
    {
        path: '/jobopenings',   // 👈 NEW route for ResumePilot
        name: 'jobopenings',
        component: () => import('../views/JobOpenings.vue')
    },
    {
        path: '/roadmap',   // 👈 NEW route for ResumePilot
        name: 'roadmap',
        component: () => import('../views/RoadMap.vue')
    },
    {
        path: '/seotools',   // 👈 NEW route for ResumePilot
        name: 'seotools',
        component: () => import('../views/SeoTools.vue')
    }
]

const router = new VueRouter({
    routes
})

export default router
