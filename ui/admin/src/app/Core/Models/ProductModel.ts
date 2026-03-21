export interface Product {
  id: number;
  name: string;
  description: string;
  price: number;
  stock: number;
  category_id: number;
  image_url?: string;
}

export interface CreateProductDto extends Omit<Product, 'id'> {}
// Dto significa "Data Transfer Object", es lo que envías al crear.
