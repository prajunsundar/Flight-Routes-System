from django.shortcuts import render,redirect
from .models import *
from .forms import SearchForm,AirportRouteForm,ShortestForm
from django.contrib import messages




def index(request):
    """index page of web,it list created new routes"""
    data=AirportRoute.objects.all() # retrieve all created routes
    return render(request,'index.html',{'data':data})




def add_airport_route(request):
    """view for adding new routes"""

    form = AirportRouteForm()
    if request.method == "POST":
        form=AirportRouteForm(request.POST) #pass the data from request into the django form
        if form.is_valid(): # checking the form fields are valid
            form.save()  # save new data in database
            return redirect('Routes:index')

    return render(request,'add route.html',{'form':form})






def nth_node_find(request):
    """ view for finding Nth node """
    result=None
    form=SearchForm()
    if request.method == "GET":
        form=SearchForm(request.GET) #pass the data from request into the django form
        if form.is_valid(): # checking the form fields are valid
            n_value=form.cleaned_data['nth_value'] #  retrieving the validated data  N value from a django form.
            position=form.cleaned_data['position'] # retrieving the validated data position from a django form.

            data=AirportRoute.objects.filter(position=position) # filtering queryset for input position

            if n_value > 0 and n_value <= len(data): #checking the Nth value for avoiding index error
                result=data[n_value-1]    #access the node from the list of nodes
            else:
                messages.info(request,'zero result found')
                return redirect('Routes:nth-node')

    return render(request,'search form.html',{'form':form,'result':result})





def longest_node_find(request):
    """view for finding largest node"""
    node=AirportRoute.objects.order_by('-duration').first() #retrieving maximum duration by sorting
    return render(request,'longest node.html',{'node':node})




def shortest_node_find(request):
    """view for finding shortest node"""
    node=None  #variable for storing shortest node
    form=ShortestForm() # Create an empty, unbound form to display to the user
    if request.method == "GET":
        form=ShortestForm(request.GET) #pass the data from request into the django form
        if form.is_valid(): # checking the form fields are valid
            position = form.cleaned_data['position'] #  retrieving the validated data  position from a django form.
            start=form.cleaned_data['from_airport'] #  retrieving the validated data value from a django form.
            end=form.cleaned_data['to_airport'] #  retrieving the validated data value from a django form.

            if not AirportRoute.objects.filter(airport_code=start,position=position).exists(): # checking airport code and position already exists
                messages.error(request,'enter correct input values')  #if not generate error message
                return redirect('Routes:shortest-node')

            elif not AirportRoute.objects.filter(airport_code=end,position=position).exists():
                messages.error(request,'enter correct input values')
                return redirect('Routes:shortest-node')

            else:
                node=AirportRoute.objects.filter(airport_code__in=[start,end],position=position).order_by('duration').first() # filter the queryset by position and airport codes
                                                                                                                              #and sort the duration to get shortest duration

    return render(request,'shortest node.html',{'form':form,'node':node})




