import { createRouter, createWebHistory } from 'vue-router'
import Login from '../pages/Basic/Login.vue'
import Register from '../pages/Basic/Register.vue'
import AdminDashboard from '../pages/Admin/AdminDashboard.vue'
import UserDashboard from '../pages/User/UserDashboard.vue'
import Home from '../pages/Basic/Home.vue'
import ViewLots from '../pages/Basic/ViewLots.vue'
import HowitWorks from '../pages/Basic/HowitWorks.vue'
import AboutUs from '../pages/Basic/AboutUs.vue'
import ManageLots from '../pages/Admin/Lots/ManageLots.vue'
import ManageUsers from '../pages/Admin/ManageUsers.vue'
import AdminLayout from '../layouts/AdminLayout.vue'
import DefaultLayout from '../layouts/DefaultLayout.vue' 
import UserLayout from '../layouts/UserLayout.vue'
import CreateLot from '../pages/Admin/Lots/CreateLot.vue'
import viewlot from '../pages/Admin/Lots/viewlot.vue'
import Editlot from '../pages/Admin/Lots/Editlot.vue'
import Booklot from '../pages/Basic/Booklot.vue'
import UserBookLot from '../pages/User/Booklot.vue'
import showBookings from '../pages/User/showBookings.vue'
import viewSlot from '../pages/Admin/Lots/viewSlot.vue'
import ViewAllBookings from '../pages/Admin/ViewAllBookings.vue'
import ViewUser from '../pages/Admin/ViewUser.vue'

const routes = [
 
  { path: '/book/:id', name: 'Booklot', component: Booklot, meta: { requiresAuth: true } },
  { path : '/lots/:id', name: 'public' , component:viewlot},
  {
    path: '/',
    component: DefaultLayout, 
    children: [
      {
        path: '',
        name: 'Home',
        component: Home
      },
      {
        path: 'lots',
        name: 'Lots',
        component: ViewLots
      },
      {
        path: 'how-it-works',
        name: 'HowitWorks',
        component: HowitWorks
      },
      {
        path: 'about',
        name: 'AboutUs',
        component: AboutUs
      },
      {
        path: 'login',
        name: 'Login',
        component: Login
        
      },
      {
        path: 'register',
        name: 'Register',
        component: Register
        
      }
    ]
  },


  {
    path: '/admin',
    component: AdminLayout, // Shared layout like sidebar + topbar
    meta: { requiresAuth: true, adminOnly: true },
    children: [
      {
        path: '',
        name: 'AdminDashboard',
        component: AdminDashboard
      },
      {
        path: 'lots',
        name: 'ManageLots',
        component: ManageLots
      },
      {
        path: 'users',
        name: 'ManageUsers',
        component: ManageUsers
      },
      {
        path: 'lots/create',
        name: 'CreateLot',
        component: CreateLot
      },
      {
      path: '/admin/lots/view/:id',
      name: 'viewlot',
      component: viewlot
    },
    {
      path: '/admin/lots/edit/:id',
      name: 'Editlot',
      component: Editlot
    },
    {
      path: '/admin/slots/view/:id',
      name: 'viewSlot',
      component: viewSlot
    },
    {
      path: '/admin/bookings',
      name:'ViewAllBookings',
      component: ViewAllBookings
    },
    {
      path: '/admin/users/view/:id',
      name: 'ViewUser',
      component: ViewUser
    }
      
    ]
  },

  {
    path: '/user/:username',
    component: UserLayout,
    meta: { requiresAuth: true },
    children: [
    {
      path: '',
      name: 'UserDashboard',
      component: UserDashboard
    },
    {
      path: 'book/:lotid',
      name: 'UserBookLot',
      component: UserBookLot
    },
    {
      path: 'lots',
      name: 'UserLots',
      component: ViewLots
    },
    {
      path: 'how-it-works',
      name: 'UserHowItWorks',
      component: HowitWorks
    },
    {
      path: 'about',
      name: 'UserAboutUs',
      component: AboutUs
    },
    {
      path:'bookings',
      name:'showBookings',
      component: showBookings
    }
  ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('jwt_token')
  let isAdmin = false

  try {
    if (token) {
      const payload = JSON.parse(atob(token.split('.')[1]))
      const raw = payload.sub?.is_admin   // ✅ Access from 'sub'
      isAdmin = localStorage.getItem('is_admin') === 'true'
      console.log("Decoded is_admin from token payload.sub:", raw, "→ isAdmin:", isAdmin)
    }
  } catch (e) {
    console.error('❌ Error decoding token:', e)
  }

  if (to.meta.requiresAuth && !token) {
    return next('/login')
  } else if (to.meta.adminOnly && !isAdmin) {
    return next('/user')
  } else {
    return next()
  }
})


export default router
