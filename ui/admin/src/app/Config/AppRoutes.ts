import { Routes } from '@angular/router';
import { LayoutComponent } from '../Layout/LayoutComponent';
import { HomeComponent } from "../Layout/Home/HomeComponent";

export const routes: Routes = [
  {
    path: '', // Este grupo hereda el Header/Footer de LayoutComponent
    component: LayoutComponent,
    children: [
      {
        path: '',
        component: HomeComponent,
      },
      {
        path: 'Auth',
        loadComponent: () => import('../Layout/Auth/AuthComponent')
          .then(m => m.AuthComponent)
      }
    ]
  },
  {
    path: 'Products/Create', // Grupo SIN el layout normal
    loadComponent: () => import('../Features/Products/Admin/ProductFormCreate/ProductFormCreate')
      .then(m => m.ProductCreateComponent)
  },
  {
    path: 'Products/Update', // Grupo SIN el layout normal
    loadComponent: () => import('../Features/Products/Admin/ProductFormUpdate/ProductFormUpdate')
      .then(m => m.ProductCreateComponent)
  },
  { path: '**', redirectTo: '' }
];
