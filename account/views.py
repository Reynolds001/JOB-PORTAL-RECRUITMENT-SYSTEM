from django.contrib.auth import authenticate,login
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer
from django.shortcuts import render, redirect
from django.contrib .auth.forms import UserCreationForm
from django.contrib import messages

def login_page(request):
   username = request.POST.get("username") 
   password = request.POST.get("passwoord")
   user = authenticate(request, username = username , password = password )
   if user is not None:
      login(request, user)
      return redirect("home")
   else:
      messages.error(request, "invalid username or password")


   return render(request,"login.html")






def register_page(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created! You can now log in.")
            return redirect("loginpage  ")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})






    
         
      

      
   




class RegisterView(APIView):
 def podt(self, request):
    serializer= RegisterSerializer(data=request.data)
    if serializer.is_valid():
       serializer.save()
       return Response(serializer.data, status=status.HTTP_201_CREATED)
       return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            tokens = RefreshToken.for_user(user)
            return Response({
                "access": str(tokens.access_token),
                "refresh": str(tokens)
            }, status=status.HTTP_200_OK)

        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

