import { Routes } from '@angular/router';
import { LoginComponent } from './features/auth/login/login.component';
import { ChatMainComponent } from './features/chat/components/chat-main/chat-main.component';
import { AuthGuard } from './core/auth/auth.guard';

export const routes: Routes = [
    {
        path: 'auth/login',
        component: LoginComponent
    },
    {
        path: 'auth/register',
        loadComponent: () => import('./features/auth/register/register').then(m => m.RegisterComponent)
    },
    {
        path: '',
        component: ChatMainComponent,
        canActivate: [AuthGuard]
    },
    {
        path: '**',
        redirectTo: ''
    }
];
