import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-product-list',
  standalone: true,
  imports: [RouterLink],
  templateUrl: './ProductFormUpdate.html',
  styleUrl: './ProductFormUpdate.css'
})
export class ProductCreateComponent {

  currentYear = new Date().getFullYear();

}
