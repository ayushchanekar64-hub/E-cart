from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth import get_user_model

User = get_user_model()

def custom_login(request):
    if request.method == 'POST':
        login_value = request.POST.get('login', '')  # This can be email or phone
        password = request.POST.get('password', '')
        
        # Manual validation
        if not login_value or not password:
            messages.error(request, 'Please enter your email/phone and password!')
            return render(request, 'registration/login.html', {'form': AuthenticationForm()})
        
        # Try to authenticate with email first
        try:
            # Check if it's an email
            if '@' in login_value:
                try:
                    user = User.objects.get(email=login_value)
                    username = user.username
                except User.DoesNotExist:
                    messages.error(request, 'No account found with this email!')
                    return render(request, 'registration/login.html', {'form': AuthenticationForm()})
            else:
                username = login_value
            
            # Authenticate
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password!')
                
        except Exception as e:
            messages.error(request, f'Login error: {str(e)}')
        
        return render(request, 'registration/login.html', {'form': AuthenticationForm()})
    
    else:
        form = AuthenticationForm()
    
    return render(request, 'registration/login.html', {'form': form})
