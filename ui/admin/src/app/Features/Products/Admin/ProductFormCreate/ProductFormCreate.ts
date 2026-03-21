import { Component } from '@angular/core';
import { RouterLink} from '@angular/router'


@Component({

  selector: 'app-product-form-create',
  standalone: true,
  imports: [RouterLink],
  templateUrl: './ProductFormCreate.html',
  styleUrl: './ProductFormCreate.css'

})

export class ProductCreateComponent {

  currentYear = new Date().getFullYear();

}
