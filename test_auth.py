#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.contrib.auth import authenticate, get_user_model
from store.custom_auth import EmailOrPhoneModelBackend

User = get_user_model()

print("=== AUTHENTICATION TEST ===")

# Get the user
try:
    user = User.objects.get(email='ayushchanekar64@gmail.com')
    print(f'User found: {user.username}')
    print(f'Email: {user.email}')
    print(f'Active: {user.is_active}')
    
    # Test password verification
    password_check = user.check_password("Ayush786")
    print(f'Password check: {password_check}')
    
    # Test with Django's authenticate function
    auth_user = authenticate(username='ayushchanekar64@gmail.com', password='Ayush786')
    print(f'Django authenticate result: {auth_user}')
    
    # Test with our custom backend directly
    backend = EmailOrPhoneModelBackend()
    auth_user2 = backend.authenticate(None, username='ayushchanekar64@gmail.com', password='Ayush786')
    print(f'Custom backend result: {auth_user2}')
    
    if auth_user2:
        print(f'✅ SUCCESS: Authenticated as {auth_user2.username}')
    else:
        print('❌ FAILED: Custom backend authentication failed')
        
except Exception as e:
    print(f'Error: {e}')
    import traceback
    traceback.print_exc()
