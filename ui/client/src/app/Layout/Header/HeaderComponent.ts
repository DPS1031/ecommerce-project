import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink, Router } from '@angular/router';
import { SearchService } from '../../Core/Services/SearchService';
import { environment } from '../../../environments/environment';

@Component({
  selector: 'app-header',
  standalone: true,
  imports: [RouterLink, CommonModule],
  templateUrl: './HeaderComponent.html',
  styleUrls: ['./HeaderComponent.css']
})

export class HeaderComponent {

  constructor(private router: Router, private searchService: SearchService) { }

  updateSearch(event: Event) {

    const value = (event.target as HTMLInputElement).value;
    this.searchService.updateSearch(value);

  }

  goToAdmin() {

    window.location.href = `${environment.adminUrl}/Auth`;

  }

}


