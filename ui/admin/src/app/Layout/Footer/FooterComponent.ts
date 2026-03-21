import { Component } from '@angular/core';

@Component({
  selector: 'app-footer',
  standalone: true,
  templateUrl: './FooterComponent.html',
  styleUrls: ['./FooterComponent.css']
})
export class FooterComponent {

  currentYear=new Date().getFullYear();

}
