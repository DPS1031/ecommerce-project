import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Product } from '../Models/ProductModel'

@Injectable({ providedIn: 'root' })

export class ProductService {

  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000/api/v1/products';

  getProducts(search?: string) {
    return this.http.get<Product[]>(this.apiUrl, { params: search ? { search } : {} });
  }
  getProduct(id: number) { return this.http.get<Product>(`${this.apiUrl}/${id}`); }

}
