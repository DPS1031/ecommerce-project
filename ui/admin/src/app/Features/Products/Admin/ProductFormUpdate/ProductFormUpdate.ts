import { Component, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router'
import { FormsModule } from '@angular/forms';
import { Router, ActivatedRoute } from '@angular/router';
import { ProductService } from '../../../../Core/Services/ProductService';
import { Product } from '../../../../Core/Models/ProductModel'

@Component({
  selector: 'app-product-form-update',
  standalone: true,
  imports: [RouterLink, FormsModule],
  templateUrl: './ProductFormUpdate.html',
  styleUrl: './ProductFormUpdate.css'
})

export class ProductUpdateComponent {

  private ProductService = inject(ProductService);
  private route = inject(ActivatedRoute);   
  private router = inject(Router);

  productId: number = 0;
  products = signal<Product[]>([]);
  UpdateData = { name: '', price: 0, category: '', stock: 0, image_url: '', description: '', is_active: true };
  errorMessage = signal<string>('');

  ngOnInit() {
    this.loadProduct();
  }

  loadProduct() {
    const id = this.route.snapshot.paramMap.get('id');
    this.productId = Number(id);
    this.ProductService.getProduct(this.productId).subscribe({
      next: (product) => {
        this.UpdateData.name = product.name;
        this.UpdateData.category = product.category;
        this.UpdateData.description = product.description;
        this.UpdateData.price = product.price;
        this.UpdateData.stock = product.stock;
        this.UpdateData.image_url = product.image_url ?? '';
        this.UpdateData.is_active = product.is_active;
      }
    })
  }

  onSubmit() {
    if (!this.UpdateData.is_active) {
      this.UpdateData.is_active = true;
    }
    this.ProductService.updateProduct(this.productId, this.UpdateData).subscribe({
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
