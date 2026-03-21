import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { AuthResponse, LoginRequest } from '../Models/AuthModel';
import { tap } from 'rxjs';
import { Injectable, signal, inject } from '@angular/core';
import { CookieService } from 'ngx-cookie-service';

@Injectable({ providedIn: 'root' })

export class AuthService {
  private http = inject(HttpClient);
  private router = inject(Router);
  private cookieService = inject(CookieService);
  private apiUrl = 'http://localhost:8000/api/v1/auth'; // Según tu guía

  // Señal para saber si el admin está logueado en toda la app
  currentUser = signal<AuthResponse | null>(null);

  login(credentials: LoginRequest) {
    return this.http.post<AuthResponse>(`${this.apiUrl}/login`, credentials).pipe(
      tap(response => {
        // Guardamos el token en Cookie
        this.cookieService.set('auth_token', response.access_token, 7, '/');
        this.currentUser.set(response);
      })
    );
  }

  getToken() {
    return this.cookieService.get('auth_token');
  }

  logout() {
    this.cookieService.delete('auth_token', '/');
    this.currentUser.set(null);
    this.router.navigate(['/auth']);
  }
}
