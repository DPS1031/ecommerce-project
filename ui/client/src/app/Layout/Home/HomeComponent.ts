import { Component, signal, computed, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { SearchService } from '../../Core/Services/SearchService';
import { ProductService } from '../../Core/Services/ProductService';
import { Product } from '../../Core/Models/ProductModel'

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './HomeComponent.html',
  styleUrls: ['./HomeComponent.css']
})

export class HomeComponent {

  private searchService = inject(SearchService);
  private ProductService = inject(ProductService);

  products = signal<Product[]>([]);

  searchQuery = this.searchService.searchQuery;

  selectedCategory = signal<string>('Todos');

  maxPrice = signal<number>(Infinity);
  minPrice = signal<number>(0);

  activePriceRange = signal<string>('all');

  ngOnInit() {
    this.loadProducts();
  }

  loadProducts() {
    this.ProductService.getProducts().subscribe(data => {
      this.products.set(data);
    });
  }

  clearFilters() {
    this.searchQuery.set('')
    this.maxPrice.set(Infinity)
    this.minPrice.set(0)
    this.selectedCategory.set('Todos')
    this.activePriceRange.set('all');
  }

  updatePriceRange(min: number, max: number, rangeId: string) {
    this.minPrice.set(min);
    this.maxPrice.set(max);
    this.activePriceRange.set(rangeId);
  }

  filteredProducts = computed(() => {
    return this.products().filter(product => {
      const matchesSearch = product.name.toLowerCase().includes(this.searchQuery().toLowerCase());
      const matchesCategory = this.selectedCategory() === 'Todos' || product.category === this.selectedCategory();
      const matchesPrice = product.price >= this.minPrice() && product.price <= this.maxPrice();

      return matchesSearch && matchesCategory && matchesPrice;
    });
  });

  changeCategory(cat: string) { this.selectedCategory.set(cat); }
  updateSearch(event: Event) {
    const value = (event.target as HTMLInputElement).value;
    this.searchQuery.set(value);
  }

}
