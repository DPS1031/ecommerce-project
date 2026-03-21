import { Injectable, signal } from '@angular/core';

@Injectable({
  providedIn: 'root'
})

export class SearchService {
  searchQuery = signal<string>('');

  updateSearch(value: string) {
    this.searchQuery.set(value);
  }

}
