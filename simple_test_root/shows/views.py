from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Show, Review

# Show Views (No changes needed)
class ShowListView(ListView):
    model = Show
    template_name = 'shows/show_list.html'
    context_object_name = 'shows'

class ShowDetailView(DetailView):
    model = Show
    template_name = 'shows/show_detail.html'
    context_object_name = 'show'

class ShowCreateView(CreateView):
    model = Show
    fields = ['title', 'genre', 'age_rating', 'description', 'image']
    template_name = 'shows/show_create_form.html'
    success_url = reverse_lazy('show_list')

class ShowUpdateView(UpdateView):
    model = Show
    fields = ['title', 'genre', 'age_rating', 'description', 'image']
    template_name = 'shows/show_update_form.html'
    success_url = reverse_lazy('show_list')

class ShowDeleteView(DeleteView):
    model = Show
    template_name = 'shows/show_delete_form.html'
    context_object_name = 'show'
    success_url = reverse_lazy('show_list')

# Review Views (Updated)
class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    fields = ['rating', 'comment']
    template_name = 'reviews/review_create_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user  # Set the current logged-in user
        form.instance.show = get_object_or_404(Show, pk=self.kwargs['show_pk'])  # Set the show based on the show_pk in the URL
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('show_detail', kwargs={'pk': self.kwargs['show_pk']})  # Redirect to the show's detail page

class ReviewUpdateView(UpdateView):
    model = Review
    fields = ['rating', 'comment']
    template_name = 'reviews/review_update_form.html'

    def get_success_url(self):
        return reverse_lazy('show_detail', kwargs={'pk': self.object.show.pk})

class ReviewDeleteView(DeleteView):
    model = Review
    template_name = 'reviews/review_delete_form.html'

    def get_success_url(self):
        return reverse_lazy('show_detail', kwargs={'pk': self.object.show.pk})

    def get_context_data(self, **kwargs):
        # Get the show related to the review
        context = super().get_context_data(**kwargs)
        context['show'] = self.object.show  # Add the show to the context
        return context
