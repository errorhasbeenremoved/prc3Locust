from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .models import Category, AnimalType, Brand, Supplier, Tag, Product, Review, Order
from .forms import (
    ProductForm, CategoryForm, AnimalTypeForm, BrandForm, 
    SupplierForm, TagForm, ReviewForm
)
from basket.forms import BasketAddProductForm

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'shop/signup.html'
    success_url = reverse_lazy('login')

@login_required
def info_view(request):
    return render(request, 'shop/info.html')

class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'shop/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        queryset = Product.objects.all()
        q = self.request.GET.get('q')
        category = self.request.GET.get('category')
        brand = self.request.GET.get('brand')
        if q: queryset = queryset.filter(name__icontains=q)
        if category: queryset = queryset.filter(category_id=category)
        if brand: queryset = queryset.filter(brand_id=brand)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['brands'] = Brand.objects.all()
        return context

class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'shop/product_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_basket'] = BasketAddProductForm()
        return context

class ProductCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_product'
    model = Product
    form_class = ProductForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_product'
    model = Product
    form_class = ProductForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_product'
    model = Product
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('product_list')

# --- КАТЕГОРИИ ---
class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'shop/category_list.html'

class CategoryCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_category'
    model = Category
    form_class = CategoryForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('category_list')

class CategoryUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_category'
    model = Category
    form_class = CategoryForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('category_list')

class CategoryDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_category'
    model = Category
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('category_list')

# --- ПИТОМЦЫ (Типы животных) ---
class AnimalTypeListView(LoginRequiredMixin, ListView):
    model = AnimalType
    template_name = 'shop/animal_type_list.html'

class AnimalTypeCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_animaltype'
    model = AnimalType
    form_class = AnimalTypeForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('animal_type_list')

class AnimalTypeUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_animaltype'
    model = AnimalType
    form_class = AnimalTypeForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('animal_type_list')

class AnimalTypeDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_animaltype'
    model = AnimalType
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('animal_type_list')

# --- БРЕНДЫ ---
class BrandListView(LoginRequiredMixin, ListView):
    model = Brand
    template_name = 'shop/brand_list.html'

class BrandCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_brand'
    model = Brand
    form_class = BrandForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('brand_list')

class BrandUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_brand'
    model = Brand
    form_class = BrandForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('brand_list')

class BrandDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_brand'
    model = Brand
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('brand_list')

# --- ПОСТАВЩИКИ ---
class SupplierListView(LoginRequiredMixin, ListView):
    model = Supplier
    template_name = 'shop/supplier_list.html'

class SupplierCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_supplier'
    model = Supplier
    form_class = SupplierForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('supplier_list')

class SupplierUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_supplier'
    model = Supplier
    form_class = SupplierForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('supplier_list')

class SupplierDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_supplier'
    model = Supplier
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('supplier_list')

# --- ТЕГИ ---
class TagListView(LoginRequiredMixin, ListView):
    model = Tag
    template_name = 'shop/tag_list.html'

class TagCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'shop.add_tag'
    model = Tag
    form_class = TagForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('tag_list')

class TagUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_tag'
    model = Tag
    form_class = TagForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('tag_list')

class TagDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_tag'
    model = Tag
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('tag_list')

# --- ОТЗЫВЫ ---
class ReviewListView(LoginRequiredMixin, ListView):
    model = Review
    template_name = 'shop/review_list.html'

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('review_list')

    def get_initial(self):
        initial = super().get_initial()
        product_id = self.request.GET.get('product_id')
        if product_id:
            initial['product'] = get_object_or_404(Product, id=product_id)
        return initial

class ReviewUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = 'shop.change_review'
    model = Review
    form_class = ReviewForm
    template_name = 'shop/generic_form.html'
    success_url = reverse_lazy('review_list')

class ReviewDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = 'shop.delete_review'
    model = Review
    template_name = 'shop/generic_confirm_delete.html'
    success_url = reverse_lazy('review_list')

class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'shop/order_list.html'
    context_object_name = 'orders'

    def get_queryset(self):
        if self.request.user.is_staff or self.request.user.has_perm('shop.view_order'):
            return Order.objects.all().order_by('-date_create')
        return Order.objects.filter(buyer_name=self.request.user.username).order_by('-date_create')