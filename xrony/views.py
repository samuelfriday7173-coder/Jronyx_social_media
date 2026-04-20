from django.shortcuts import render,redirect
from .models import Room, Topic,Message 
from .form import RoomForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User 
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm

def registrations(request):
    page= 'register'
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.username= user.username.lower()
            user.save()
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, "error in registration")
    context = {'form':form, 'page':page}
    return render(request, 'xrony/login_registration.html', context)
    

def loginPage(request):
    page = 'loginPage'
    context ={'page':page}
    if request.user.is_authenticated:
        return render('home')
        
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            username = User.objects.get(username=username)
        except: 
            messages.error(request,'no user with this credentials found.')  
        user = authenticate(username = username, password= password) 
        if user is not None:
            login(request, user)   
            return redirect('home')
        else:
            messages.error(request, 'Incorrect credentials ')
    return render(request, 'xrony//login_registration.html',context)

def logoutSec(request): 
    logout(request)
    return redirect('home') 
    
def home(request):
    q = request.GET.get('q') if request.GET.get('q') !=None else '' 
    rooms = Room.objects.filter(Q(topic__name__icontains = q)| Q(host__username__icontains = q)| Q(name__icontains = q))
    room_count = rooms.count()
    topics = Topic.objects.all()
    room_messages = Message.objects.filter(Q(room__topic__name__icontains=q))
    context = {'rooms':rooms, 'topics':topics, 'room_count':room_count,'room_messages': room_messages}
    return render(request,'xrony/home.html', context)

def room(request, pk):
    rooms = Room.objects.get(id=pk)
    room_message = rooms.message_set.all().order_by('-created')
    participants = rooms.participant.all()
    if request.method == 'POST':
        message =Message.objects.create(
            room = rooms,
            messenger= request.user,
            text = request.POST.get('body')          
        ) 
        rooms.participant.add(request.user)
        return redirect('room', pk=rooms.id)
    context = {'rooms':rooms, 'room_message':room_message, 'participants': participants}
    return render(request,'xrony/room.html', context)


def userProfile(request, pk):
    user = User.objects.get(id=pk)
    rooms = user.room_set.all().order_by('-updated')
    room_message = user.message_set.all()
    topics = Topic.objects.all
    context ={'user':user, 'rooms':rooms, 'rooms':rooms, 'room_messages':room_message, 'topics':topics}
    return render(request, 'xrony/profile.html', context)

@login_required(login_url='login-page')
def createRoom(request):
    form = RoomForm()
    if request.method =='POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            room = form.save(commit= False)
            room.host = request.user
            room.save()
            return redirect('home')
    context={'form':form}
    return render(request, 'xrony/room_form.html', context)

@login_required(login_url ='login-page')
def updateRoom(request, pk):
    room = Room.objects.get(id = pk)
    form = RoomForm(instance=room)
    context = {'room':room, 'form':form}
    if request.method == 'POST':
        form = RoomForm(request.POST, instance = room)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'xrony/room_form.html', context)
    
@login_required(login_url =' login-page')
def deleteRoom(request, pk):
    room = Room.objects.get(id = pk)
    if request.method == 'POST':
         room.delete()
         return redirect('home')
    return render(request,'xrony/delete.html', {'obj':room})

@login_required(login_url ='login-page')

def deleteMessage(request,pk):
    message = Message.objects.get(id =pk)
    if request.user != message.messenger: 
        messages.error(request,'you are not allowed to do that') 
    if request.method == 'POST':
        message.delete() 
        return redirect('home') 
    return render(request, 'xrony/delete.html', {'obj': messages}) 

