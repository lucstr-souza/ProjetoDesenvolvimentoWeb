import django.core.validators
from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Book', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('titulo', models.CharField(max_length=255)), ('autor', models.CharField(max_length=255)),
            ('genero', models.CharField(blank=True, max_length=108)),
            ('num_paginas', models.PositiveIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1)])),
            ('ano_publicacao', models.PositiveIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(3000)])),
            ('capa_url', models.URLField(blank=True, max_length=500)), ('open_library_id', models.CharField(blank=True, db_index=True, max_length=100)),
            ('criado_em', models.DateTimeField(auto_now_add=True)),
        ], options={'ordering': ['titulo']}),
        migrations.CreateModel(name='LibraryItem', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('status_leitura', models.CharField(choices=[('quero_ler','Quero ler'),('lendo','Lendo'),('lido','Lido'),('abandonado','Abandonado')], default='quero_ler', max_length=20)),
            ('nota', models.PositiveSmallIntegerField(blank=True, null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)])),
            ('paginas_lidas', models.PositiveIntegerField(default=0)), ('data_adicao', models.DateTimeField(auto_now_add=True)),
            ('data_inicio', models.DateField(blank=True, null=True)), ('data_conclusao', models.DateField(blank=True, null=True)),
            ('livro', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='itens_biblioteca', to='library.book')),
            ('usuario', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='itens_biblioteca', to=settings.AUTH_USER_MODEL)),
        ], options={'ordering': ['-data_adicao']}),
        migrations.CreateModel(name='AnnualGoal', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('ano', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(2000), django.core.validators.MaxValueValidator(3000)])),
            ('qtd_livros_objetivo', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])),
            ('criado_em', models.DateTimeField(auto_now_add=True)),
            ('usuario', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='metas_anuais', to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name='ReadingSession', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('data_sessao', models.DateField()), ('paginas_lidas', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])),
            ('tempo_minutos', models.PositiveIntegerField(blank=True, null=True)), ('data_registro', models.DateTimeField(auto_now_add=True)),
            ('item_biblioteca', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sessoes', to='library.libraryitem')),
        ], options={'ordering': ['-data_sessao', '-data_registro']}),
        migrations.AddConstraint(model_name='libraryitem', constraint=models.UniqueConstraint(fields=('usuario','livro'), name='uk_usuario_livro')),
        migrations.AddConstraint(model_name='annualgoal', constraint=models.UniqueConstraint(fields=('usuario','ano'), name='uk_usuario_ano')),
    ]
