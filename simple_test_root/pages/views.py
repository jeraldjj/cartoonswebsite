from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
from datetime import date

from . models import Page
from .contact import ContactForm

def index(request, pagename=''):
	pagename = '/' + pagename
	pg = get_object_or_404(Page, permalink=pagename)
	t = date.today()
	month = t.strftime('%b')
	year = t.year
	context = {
		'title': pg.title,
		'content': pg.bodytext,
		'last_updated': pg.update_date,
		'page_list': Page.objects.exclude(permalink='/'),
		'welcome': f'Welcome to {month}{year}',
		'pic' : pg.pic
		}
	return render(request, 'pages/page.html', context)




def contact(request):
	submitted = False
	if request.method == 'POST':
		form = ContactForm(request.POST)
		if form.is_valid():
			cd = form.cleaned_data
			con = get_connection('django.core.mail.backends.console.EmailBackend')
			send_mail(
				cd['subject'],
				cd['message'],
				cd.get('email', 'noreply@dcu.ie'),
				['student@dcu.ie'],
				connection=con
			)
			return HttpResponseRedirect('/contact?submitted=True')
	else:
		form = ContactForm()
		if 'submitted' in request.GET:
			submitted = True
	context = {
		'form': form,
		'page_list': Page.objects.exclude(permalink='/'),
		'submitted': submitted
	}
	return render(request, 'pages/contact.html', context)


# Create your views here.
