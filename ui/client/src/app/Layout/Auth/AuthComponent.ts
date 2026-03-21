import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../Core/Services/AuthService';
import { Router } from '@angular/router';

@Component({
  selector: 'app-auth',
  standalone: true,
  imports: [FormsModule], // Necesario para usar ngModel en tu formulario
  templateUrl: './AuthComponent.html', // Aquí apuntas a tu HTML de diseño
  styleUrl: './AuthComponent.css'    // Aquí a tu CSS de diseño
})
export class AuthComponent {
  private authService = inject(AuthService);
  private router = inject(Router);

  loginData = { email: '', password: '' };
  errorMessage = signal<string>('');

  onSubmit() {
    this.authService.login(this.loginData).subscribe({
      next: () => {
        this.router.navigate(['/admin/dashboard']);
      },
      error: (err) => {
        this.errorMessage.set('Error: Verifica tus credenciales');
      }
    });
  }

  backToStore() {

    window.location.href = 'http://localhost:4200';
    
  }

}
