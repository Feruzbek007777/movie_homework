from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import permission_required, login_required
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from unicodedata import category
from django.urls import reverse_lazy


from .models import Category, News, Comment, Profile
from .forms import CommentForm, NewsForm


class HomeView(ListView):
    # model = Newsp
    # queryset = News.objects.filter(published=True)
    template_name = "news/index.html"
    context_object_name = "newses"
    extra_context = {
        "title": "Barcha maqolalar"
    }
    ordering = ['-created']

    def get_queryset(self):
        queryset = News.objects.filter(published=True)
        ordering = self.get_ordering()
        if ordering:
            if isinstance(ordering, str):
                ordering = (ordering,)
            queryset = queryset.order_by(*ordering)
        return queryset

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data()
        context["categories"] = Category.objects.all()
        return context


class NewsByCategoryView(HomeView):
    def get_queryset(self):
        queryset = News.objects.filter(published=True, category_id=self.kwargs.get("category_id"))
        return queryset


class NewsDetailView(DetailView):
    model = News
    pk_url_kwarg = "news_id"

    extra_context = {
        "categories": Category.objects.all(),
        'form': CommentForm(),
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        news = context.get("news")
        news.views += 1
        news.save()
        context["title"] = news.title
        context["comments"] = Comment.objects.filter(news=news)
        return context


# @login_required
# def news_detail(request: HttpRequest, pk: int):
#     categories = Category.objects.all()
#     news = get_object_or_404(News, pk=pk, published=True)
#     comments = Comment.objects.filter(news=news)
#
#     news.views += 1
#     news.save()
#
#     context = {
#         "news": news,
#         "categories": categories,
#         "title": news.title,
#         'form': CommentForm(),
#         "comments": comments
#     }
#     return render(request, "news/news-detail.html", context)


class SaveCommentView(View):
    def post(self, request, news_id: int):
        if request.method == "POST":
            form = CommentForm(data=request.POST)
            if form.is_valid():
                Comment.objects.create(
                    text=request.POST.get("text"),
                    news_id=news_id,
                    user=request.user
                )
        return redirect("news_detail", news_id=news_id)


class CreateNewsView(PermissionRequiredMixin, CreateView):
    model = News
    # fields = ['title', 'description', 'image', 'video','published', 'category', 'author']
    form_class = NewsForm
    template_name = 'news/add-news.html'
    # success_url = reverse_lazy('home')
    permission_required = 'news.add_news'

    def form_valid(self, form):
        news = form.save(commit=False)
        news.author = self.request.user
        news.save()
        messages.success(self.request, "Maqola muvaffaqiyatli saqlandi !!1")
        return super().form_valid(form)




# @permission_required('news.add_news', raise_exception=True)
# def save_news(request: HttpRequest):
#     if request.method == "POST":
#         form = NewsForm(data=request.POST, files=request.FILES)
#         if form.is_valid():
#             news = form.save(commit=False)
#             messages.success(request, "Maqola qo'shildi!!!")
#             return redirect("news_detail", pk=news.pk)
#     else:
#         form = NewsForm()
#     context = {
#         "form": form
#     }
#     return render(request, "news/add-news.html", context)


@permission_required('news.change_news', raise_exception=True)
def update_news(request, pk: int):
    news = get_object_or_404(News, pk=pk)
    if request.method == "POST":
        form = NewsForm(data=request.POST, files=request.FILES, instance=news)
        if form.is_valid():
            news = form.save()
            messages.success(request, "Maqola o'zgartirildi!!!")
            return redirect("news_detail", pk=news.pk)
    else:
        form = NewsForm(instance=news)
    context = {
        "form": form
    }
    return render(request, "news/add-news.html", context)


@permission_required('news.delete_news', raise_exception=True)
def delete_news(request, pk: int):
    news = get_object_or_404(News, pk=pk)
    if request.method == "POST":
        news.delete()
        messages.success(request, "Maqola o'chirildi!!!")
        return redirect("home")
    else:
        context = {
            "title": news.title
        }
        messages.warning(request, "Aniq o'chirmoqchimisiz?")
        return render(request, "news/confirm-delete.html", context)

# class NewsDeleteView(PermissionRequiredMixin, DetailView):




class ProfileView(View):
    def get(self, request, username: str):
        user = get_object_or_404(User, username=username)
        context = {
            "user": user,
            "title": str(user.username).title() + " profili"
        }
        try:
            profile = Profile.objects.get(user=user)
            context["profile"] = profile
        except:
            pass
        return render(request, "profile.html", context)


# def home(request: HttpRequest):
#     newses = News.objects.all()
#     categories = Category.objects.all()
#
#     context = {
#         "newses": newses,
#         "categories": categories,
#         "title": "Barcha maqolalar"
#     }
#
#     return render(request, "news/index.html", context)


# def news_by_category(request, category_id: int):
#     newses = News.objects.filter(category_id=category_id)
#     categories = Category.objects.all()
#
#     context = {
#         "newses": newses,
#         "categories": categories,
#         "title": get_object_or_404(Category, pk=category_id).name
#     }
#     return render(request, "news/index.html", context)



# def profile(request, username: str):
#     user = get_object_or_404(User, username=username)
#     context = {
#         "user": user,
#         "title": str(user.username).title() + " profili"
#     }
#     try:
#         profile = Profile.objects.get(user=user)
#         context["profile"] = profile
#     except:
#         pass
#     return render(request, "profile.html", context)