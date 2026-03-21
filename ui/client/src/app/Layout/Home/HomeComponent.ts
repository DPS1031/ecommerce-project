import { Component, signal, computed, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { SearchService } from '../../Core/Services/search.service';


export interface Product {
  id: number;
  name: string;
  price: number;
  category: string;
  rating: number;
  image: string;
}

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './HomeComponent.html',
  styleUrls: ['./HomeComponent.css']
})

export class HomeComponent {

  private searchService = inject(SearchService);

  products = signal<Product[]>([
    { id: 1, name: 'Auriculares Premium', price: 299.99, category: 'Audio', rating: 4.8, image: 'https://images.unsplash.com/photo-1749545849681-37e7b302fdb6?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxtb2Rlcm4lMjBoZWFkcGhvbmVzJTIwYmxhY2slMjBiYWNrZ3JvdW5kfGVufDF8fHx8MTc2OTkwNjYwNXww&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 2, name: 'Laptop Intel i7', price: 1299.99, category: 'Computadoras', rating: 4.9, image: 'https://images.unsplash.com/flagged/photo-1576697010739-6373b63f3204?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxsYXB0b3AlMjBjb21wdXRlciUyMGRlc2t8ZW58MXx8fHwxNzY5ODE3MDM3fDA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 3, name: 'Smartwatch GPS', price: 399.99, category: 'Electrónica', rating: 4.6, image: 'https://images.unsplash.com/photo-1716234479503-c460b87bdf98?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzbWFydCUyMHdhdGNoJTIwd2VhcmFibGV8ZW58MXx8fHwxNzY5ODA4MTQxfDA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 4, name: 'Cámara Profesional 4K con Lentes', price: 2499.99, category: 'Cámaras', rating: 4.9, image: 'https://images.unsplash.com/photo-1764557359097-f15dd0c0a17b?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxjYW1lcmElMjBwaG90b2dyYXBoeSUyMGVxdWlwbWVudHxlbnwxfHx8fDE3Njk4MjA4ODl8MA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 5, name: 'Teclado Mecánico RGB Gaming', price: 159.99, category: 'Accesorios', rating: 4.7, image: 'https://images.unsplash.com/photo-1656711081969-9d16ebc2d210?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxnYW1pbmclMjBrZXlib2FyZCUyMG1lY2hhbmljYWx8ZW58MXx8fHwxNzY5ODY5NzIxfDA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 6, name: 'Smartphone 5G 256GB', price: 899.99, category: 'Electrónica', rating: 4.8, image: 'https://images.unsplash.com/photo-1741061963569-9d0ef54d10d2?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzbWFydHBob25lJTIwbW9iaWxlJTIwcGhvbmV8ZW58MXx8fHwxNzY5ODk1Mjk2fDA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 7, name: 'Altavoz Bluetooth Portátil', price: 79.99, category: 'Audio', rating: 4.5, image: 'https://images.unsplash.com/photo-1547052178-7f2c5a20c332?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx3aXJlbGVzcyUyMHNwZWFrZXIlMjBibHVldG9vdGh8ZW58MXx8fHwxNzY5ODA2MTMwfDA&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },
    { id: 8, name: 'Tablet 11" WiFi 128GB', price: 549.99, category: 'Electrónica', rating: 4.7, image: 'https://images.unsplash.com/photo-1561154464-82e9adf32764?crop=entropy&amp;cs=tinysrgb&amp;fit=max&amp;fm=jpg&amp;ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx0YWJsZXQlMjBkZXZpY2UlMjBpcGFkfGVufDF8fHx8MTc2OTg0OTEzMHww&amp;ixlib=rb-4.1.0&amp;q=80&amp;w=1080' },

  ]);

  searchQuery = this.searchService.searchQuery;

  selectedCategory = signal<string>('Todos');

  maxPrice = signal<number>(Infinity);
  minPrice = signal<number>(0);

  activePriceRange = signal<string>('all');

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
