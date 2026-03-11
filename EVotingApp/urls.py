# from django.urls import path

# from . import views

# urlpatterns = [path("index.html", views.index, name="index"),
# 	       path('Login.html', views.Login, name="Login"), 
# 	       path('Register.html', views.Register, name="Register"),
# 	       path('Signup', views.Signup, name="Signup"),
# 	       path('UserLogin', views.UserLogin, name="UserLogin"),
# 	       path('Admin.html', views.Admin, name="Admin"), 
# 	       path('AdminLogin', views.AdminLogin, name="AdminLogin"),	 
# 	       path('AddParty.html', views.AddParty, name="AddParty"),
# 	       path('AddPartyAction', views.AddPartyAction, name="AddPartyAction"),
# 	       path('ViewParty', views.ViewParty, name="ViewParty"), 
# 	       path('ViewVotes', views.ViewVotes, name="ViewVotes"),
# 	       path("WebCam", views.WebCam, name="WebCam"),
# 	       path("ValidateUser", views.ValidateUser, name="ValidateUser"),
# 	       path("CastVote.html", views.CastVote, name="CastVote"),
# 	       path("FinishVote", views.FinishVote, name="FinishVote"),
# ]


# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.index, name="index"),         # root URL -> index view
# 	path("index.html", views.index, name="index_html"),  # optional: keep /index.html too

    
#     path("index.html", views.index, name="index"),
#     path('Login.html', views.Login, name="Login"),
#    path('Register.html', views.register_view, name="Register"),
#     path('Signup', views.Signup, name="Signup"),
#     path('UserLogin', views.UserLogin, name="UserLogin"),
#     path('Admin.html', views.Admin, name="Admin"),
#     path('AdminLogin', views.AdminLogin, name="AdminLogin"),
#    path('AddParty.html', views.add_party_view, name="AddParty"),
#     path('AddPartyAction', views.AddPartyAction, name="AddPartyAction"),
#     path('ViewParty', views.ViewParty, name="ViewParty"),
#     path('ViewVotes', views.ViewVotes, name="ViewVotes"),
#     path("WebCam", views.WebCam, name="WebCam"),
#     path("ValidateUser", views.ValidateUser, name="ValidateUser"),
#     path("CastVote.html", views.CastVote, name="CastVote"),
#     path("FinishVote", views.FinishVote, name="FinishVote"),
# ]


# ------------------------------------------------
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("index.html", views.index, name="index_html"),

    path("Login.html", views.Login, name="Login"),
    path("Register.html", views.register_view, name="Register"),
    path("Signup", views.Signup, name="Signup"),
    path("UserLogin", views.UserLogin, name="UserLogin"),
    path("Admin.html", views.Admin, name="Admin"),
    path("AdminLogin", views.AdminLogin, name="AdminLogin"),

    path("AddParty.html", views.add_party_view, name="AddParty"),
    path("AddPartyAction", views.AddPartyAction, name="AddPartyAction"),

    path("ViewParty", views.ViewParty, name="ViewParty"),
    path("ViewVotes", views.ViewVotes, name="ViewVotes"),

    path("WebCam", views.WebCam, name="WebCam"),
    path("ValidateUser", views.ValidateUser, name="ValidateUser"),
    path("CastVote.html", views.CastVote, name="CastVote"),
    path("FinishVote", views.FinishVote, name="FinishVote"),
]
