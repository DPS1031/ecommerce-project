import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { CreateProductDto, Product } from '../Models/ProductModel'

@Injectable({ providedIn: 'root' })

export class ProductService {

  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000/api/v1/admin/products';

  getProducts(search?: string) {
    return this.http.get<Product[]>(this.apiUrl, { withCredentials: true, params: search ? { search } : {} });
  }
  getProduct(id: number) { return this.http.get<Product>(`${this.apiUrl}/${id}`, { withCredentials: true }); }
  createProduct(product: CreateProductDto) { return this.http.post<Product>(this.apiUrl, product, { withCredentials: true }) }
  updateProduct(id: number, product: Partial<Product>) { return this.http.put(`${this.apiUrl}/${id}`, product, { withCredentials: true }) }
  deleteProduct(id: number) { return this.http.delete(`${this.apiUrl}/${id}`, { withCredentials: true }) }

}
