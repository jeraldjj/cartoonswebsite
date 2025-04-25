from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator
from django.contrib.auth.models import Group
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Show, Review
from django.contrib import messages
from django.views.decorators.http import require_POST


@require_POST 
@login_required
def vote_show(request, pk):
    show = get_object_or_404(Show, pk=pk)
    user = request.user

    if user in show.voters.all():
        messages.warning(request, "You have already voted for this show.")
    else:
        show.votes += 1
        show.voters.add(user)
        show.save()
        messages.success(request, "Thanks for voting!")

    return redirect('show_detail', pk=pk)

def is_media_agent(user):
    return user.is_authenticated and user.groups.filter(name='MediaAgent').exists()

class ShowListView(ListView):
    model = Show
    template_name = 'shows/show_list.html'
    context_object_name = 'shows'

class ShowDetailView(DetailView):
    model = Show
    template_name = 'shows/show_detail.html'
    context_object_name = 'show'

@method_decorator([login_required, user_passes_test(is_media_agent)], name='dispatch')
class ShowCreateView(CreateView):
    model = Show
    fields = ['title', 'genre', 'age_rating', 'description', 'image']
    template_name = 'shows/show_create_form.html'
    success_url = reverse_lazy('show_list')

@method_decorator([login_required, user_passes_test(is_media_agent)], name='dispatch')
class ShowUpdateView(UpdateView):
    model = Show
    fields = ['title', 'genre', 'age_rating', 'description', 'image']
    template_name = 'shows/show_update_form.html'
    success_url = reverse_lazy('show_list')

@method_decorator([login_required, user_passes_test(is_media_agent)], name='dispatch')
class ShowDeleteView(DeleteView):
    model = Show
    template_name = 'shows/show_delete_form.html'
    context_object_name = 'show'
    success_url = reverse_lazy('show_list')

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    fields = ['rating', 'comment']
    template_name = 'reviews/review_create_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.show = get_object_or_404(Show, pk=self.kwargs['show_pk'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('show_detail', kwargs={'pk': self.kwargs['show_pk']})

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
        context = super().get_context_data(**kwargs)
        context['show'] = self.object.show
        return context
    

