from django.urls import path
from .views import *
app_name='Routes'

urlpatterns=[
    path('',index,name='index'),
    path('add/new_route/',add_airport_route,name='add-route'), # for new routes
    path('find/nth_node/', nth_node_find, name='nth-node'),  # finding Nth node
    path('find/longest_node/', longest_node_find, name='longest-node'), # finding longest node
    path('find/shortest_node/', shortest_node_find, name='shortest-node'), #finding shortest node


]