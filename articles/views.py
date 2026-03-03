from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from .models import Article, Author
from .forms import ArticleForm, AuthorForm
from django.shortcuts import redirect, get_object_or_404



# Create your views here.

class ArticleView(View):
    def get(self,request):
        my_data="Nat"
        return render(request, "article_list.html", {"data": my_data})
        return HttpResponse("Hola Artículo")


class ArticleListView(ListView):
    model=Article
    context_object_name="articles_list"
    

class ArticleDetailView(DetailView):
    model=Article
    context_object_name="article"


class NewArticleForm(View):
    def get(self,request):
        form=ArticleForm()
        return render(request, "new_article_form.html", {"form": form})
    
    def post(self, request):
        form = ArticleForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('all_articles')
        
        return render(request, 'new_article:form.html',{'form':form})


class EditArticleView(View):

    def get(self, request, id):
        instance = get_object_or_404(Article, id=id)
        form = ArticleForm(instance=instance)
        return render(request, 'form_template.html', {'form': form})

    def post(self, request, id):
        instance = get_object_or_404(Article, id=id)
        form = ArticleForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect('all_articles')
        return render(request, 'form_template.html', {'form': form})
    
class EditAuthorView(View):

    def get(self, request, id):
        author = get_object_or_404(Author, id=id)
        form = AuthorForm(instance=author)
        return render(request, "author_form.html", {"form": form})


    def post(self, request, id):
        author = get_object_or_404(Author, id=id)
        form = AuthorForm(request.POST, instance=author)

        if form.is_valid():
            form.save()
            return redirect("edit_author", id=author.id)

        return render(request, "author_form.html", {"form": form})

