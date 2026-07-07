import { createRouter, createWebHistory } from 'vue-router'
import DeskView from '@/views/Desk.vue'
import Management from '@/sidebar_tabs/Management.vue'


const routes = [
 
  {
    path: '/',
    component: DeskView,
    children: [
      {
        path: '',
        redirect: 'management'
      },
      {
        path: 'management',
        name: 'management',
        component: Management,
      },
     
    ]
  }
]

const router = createRouter({
  history: createWebHistory('/monthly-dashboard'),
  routes,
})

export default router
