import { Component, OnInit, inject, signal, computed } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ProductService } from '../../Core/Services/ProductService';
import { Product } from '../../Core/Models/ProductModel'
import { Subject } from 'rxjs';
import { debounceTime } from 'rxjs/operators';


@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './HomeComponent.html',
  styleUrls: ['./HomeComponent.css']
})

export class HomeComponent implements OnInit {

  private ProductService = inject(ProductService);
  private searchSubject = new Subject<string>();

  searchQuery = signal<string>('');


  products = signal<Product[]>([]);


  totalProducts = computed(() => this.products().length);
  totalCategories = computed(() => new Set(this.products().map(c => c.category)).size);
  inventoryValue = computed(() =>
    this.products().reduce((acc, p) => acc + (p.price * p.stock), 0)
  );

  ngOnInit() {
    this.loadProducts();
    this.searchSubject.pipe(debounceTime(400)).subscribe(query => {
      this.searchQuery.set(query);
      this.loadProducts();
    });
  }

  onSearch(event: Event) {
    const value = (event.target as HTMLInputElement).value;
    this.searchSubject.next(value);
  }

  loadProducts() {
    this.ProductService.getProducts(this.searchQuery()).subscribe(data => {
      this.products.set(data);
    });
  }

  onDelete(id: number) {
    if (confirm('Are you sure you want to delete this product?')) {
      this.ProductService.deleteProduct(id).subscribe(() => {
        this.loadProducts();
      });
    }
  }

}
