import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { AuthResponse, LoginRequest, UserResponse } from '../Models/AuthModel';
import { tap } from 'rxjs';
import { Injectable, signal, inject } from '@angular/core';

@Injectable({ providedIn: 'root' })

export class AuthService {
  private http = inject(HttpClient);
  private router = inject(Router);
  private apiUrl = 'http://localhost:8000/api/v1/auth';
  currentUser = signal<UserResponse | null>(null);

  login(credentials: LoginRequest) {
    return this.http.post<AuthResponse>(`${this.apiUrl}/login`, credentials, { withCredentials: true }).pipe(
      tap(response => {
        this.currentUser.set(response.user);
      })
    );
  }

  logout() {
    this.http.post(`${this.apiUrl}/logout`, null, { withCredentials: true }).subscribe({
      next: () => {
        this.currentUser.set(null);
        this.router.navigate(['/Auth'])
      },
      error: () => {
        this.currentUser.set(null);
        this.router.navigate(['/Auth'])
      }
    })
  }
}
