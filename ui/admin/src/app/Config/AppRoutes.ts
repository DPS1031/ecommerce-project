import { Routes } from '@angular/router';
import { LayoutComponent } from '../Layout/LayoutComponent';
import { HomeComponent } from "../Layout/Home/HomeComponent";

export const routes: Routes = [
  {
    path: '',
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
    path: 'Products/Create',
    loadComponent: () => import('../Features/Products/Admin/ProductFormCreate/ProductFormCreate')
      .then(m => m.ProductCreateComponent)
  },
  {
    path: 'Products/Update/:id',
    loadComponent: () => import('../Features/Products/Admin/ProductFormUpdate/ProductFormUpdate')
      .then(m => m.ProductUpdateComponent)
  },
  { path: '**', redirectTo: '' }
];
