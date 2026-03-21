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
        component: HomeComponent
      },
      {
        path: 'Auth',
        loadComponent: () => import('../Layout/Auth/AuthComponent')
          .then(m => m.AuthComponent)
      },
      {
        path: 'products/:id',
        loadComponent: () => import('../Features/Products/ProductDetail/ProductDetailComponent')
          .then(m => m.ProductDetailComponent)
      }
    ]
  },
  { path: '**', redirectTo: '' },
];
