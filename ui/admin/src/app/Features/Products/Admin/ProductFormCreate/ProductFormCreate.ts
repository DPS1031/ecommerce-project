import { Component, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router'
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ProductService } from '../../../../Core/Services/ProductService';



@Component({

  selector: 'app-product-form-create',
  standalone: true,
  imports: [RouterLink, FormsModule],
  templateUrl: './ProductFormCreate.html',
  styleUrl: './ProductFormCreate.css'

})

export class ProductCreateComponent {

  private ProductService = inject(ProductService);
  private router = inject(Router);

  CreationData = { name: '', price: 0, category: '', stock: 0, image_url: '', description: ''};
  errorMessage = signal<string>('');

  onSubmit() {
    this.ProductService.createProduct(this.CreationData).subscribe({
      next: () => {
        this.router.navigate(['/']);
      },
      error: (err) => {
        this.errorMessage.set('Error: Verifica tus credenciales');
      }
    });
  }

  currentYear = new Date().getFullYear();

}
