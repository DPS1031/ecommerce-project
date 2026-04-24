export interface LoginRequest {
  email: string;
  password: string;
}

export interface UserResponse {

  id: number;
  name: string;
  email: string;
  role: "admin" | "superadmin";
  is_active: boolean;
  created_at: string;
  updated_at: string;

}

export interface AuthResponse {
  message: string;
  user: UserResponse;
}
