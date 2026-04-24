export interface Product {
  id: number;
  name: string;
  description: string;
  price: number;
  stock: number;
  category: string;
  image_url?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;

}

export interface CreateProductDto extends Omit<Product, 'id' | 'is_active' | 'created_at' | 'updated_at'> {}

