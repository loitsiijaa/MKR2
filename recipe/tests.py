from django.test import TestCase, Client
from django.urls import reverse
from .models import Category, Recipe


class MainViewTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name='Desserts')
        for i in range(7):
            Recipe.objects.create(
                title=f'Recipe {i}',
                description=f'Description {i}',
                category=self.category
            )

    def test_main_url_exists(self):
        response = self.client.get(reverse('main'))
        self.assertEqual(response.status_code, 200)

    def test_main_uses_correct_template(self):
        response = self.client.get(reverse('main'))
        self.assertTemplateUsed(response, 'recipe/main.html')

    def test_main_returns_only_5_recipes(self):
        response = self.client.get(reverse('main'))
        self.assertEqual(len(response.context['latest_recipes']), 5)

    def test_main_returns_latest_recipes(self):
        response = self.client.get(reverse('main'))
        recipes = list(response.context['latest_recipes'])
        self.assertEqual(recipes[0].title, 'Recipe 6')


class CategoryListViewTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.category1 = Category.objects.create(name='Desserts')
        self.category2 = Category.objects.create(name='Soups')
        Recipe.objects.create(
            title='Cake',
            description='Sweet cake',
            category=self.category1
        )
        Recipe.objects.create(
            title='Pie',
            description='Apple pie',
            category=self.category1
        )
        Recipe.objects.create(
            title='Borsch',
            description='Ukrainian borsch',
            category=self.category2
        )

    def test_category_list_url_exists(self):
        response = self.client.get(reverse('category_list'))
        self.assertEqual(response.status_code, 200)

    def test_category_list_uses_correct_template(self):
        response = self.client.get(reverse('category_list'))
        self.assertTemplateUsed(response, 'recipe/category_list.html')

    def test_category_list_returns_all_categories(self):
        response = self.client.get(reverse('category_list'))
        self.assertEqual(len(response.context['categories']), 2)

    def test_category_list_returns_recipe_count(self):
        response = self.client.get(reverse('category_list'))
        categories = {c.name: c.recipe_count for c in response.context['categories']}
        self.assertEqual(categories['Desserts'], 2)
        self.assertEqual(categories['Soups'], 1)