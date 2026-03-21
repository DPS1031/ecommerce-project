import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { CreateProductDto, Product } from '../Models/ProductModel'

@Injectable({ providedIn: 'root' })

export class ProductService {

  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000/api/v1/products';

  getProducts() { return this.http.get<Product[]>(this.apiUrl); }
  getProduct(id: number) { return this.http.get<Product>(`${this.apiUrl}/${id}`); }
  createProduct(product: CreateProductDto) { return this.http.post<Product>(this.apiUrl, product); }
  updateProduct(id: number, product: Partial<Product>) { return this.http.put(`${this.apiUrl}/${id}`, product); }
  deleteProduct(id: number) { return this.http.delete(`${this.apiUrl}/${id}`); }

}
