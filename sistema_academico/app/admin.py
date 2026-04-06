from django.contrib import admin
from .models import *


class PessoaInline(admin.TabularInline):
    model = Pessoa
    extra = 1
    fk_name = 'ocupacao'


class CursoInline(admin.TabularInline):
    model = Curso
    extra = 1


class CursoDisciplinaInline(admin.TabularInline):
    model = CursoDisciplina
    extra = 1


class AvaliacaoInline(admin.TabularInline):
    model = Avaliacao
    extra = 1


@admin.register(Cidade)
class CidadeAdmin(admin.ModelAdmin):
    list_display = ['nome', 'uf']
    search_fields = ['nome', 'uf']
    list_filter = ['uf']


@admin.register(Ocupacao)
class OcupacaoAdmin(admin.ModelAdmin):
    list_display = ['nome']
    search_fields = ['nome']
    inlines = [PessoaInline]


@admin.register(Pessoa)
class PessoaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf', 'email', 'ocupacao', 'cidade']
    search_fields = ['nome', 'cpf', 'email']
    list_filter = ['ocupacao', 'cidade']


@admin.register(InstituicaoEnsino)
class InstituicaoEnsinoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'site', 'telefone', 'cidade']
    search_fields = ['nome']
    inlines = [CursoInline]


@admin.register(AreaSaber)
class AreaSaberAdmin(admin.ModelAdmin):
    list_display = ['nome']
    search_fields = ['nome']
    inlines = [CursoInline]


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'carga_horaria_total', 'duracao_meses', 'area_saber', 'instituicao']
    search_fields = ['nome']
    list_filter = ['area_saber', 'instituicao']
    inlines = [CursoDisciplinaInline]


@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ['nome']


@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'curso', 'turno']
    search_fields = ['nome']
    list_filter = ['curso', 'turno']


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'area_saber']
    search_fields = ['nome']
    list_filter = ['area_saber']
    inlines = [AvaliacaoInline]


@admin.register(Periodo)
class PeriodoAdmin(admin.ModelAdmin):
    list_display = ['nome']


@admin.register(CursoDisciplina)
class CursoDisciplinaAdmin(admin.ModelAdmin):
    list_display = ['curso', 'disciplina', 'carga_horaria', 'periodo']
    list_filter = ['curso', 'disciplina']


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ['pessoa', 'curso', 'instituicao', 'turma', 'data_inicio', 'data_previsao_termino']
    search_fields = ['pessoa__nome', 'curso__nome']
    list_filter = ['curso', 'instituicao']


@admin.register(AvaliacaoTipo)
class AvaliacaoTipoAdmin(admin.ModelAdmin):
    list_display = ['nome']


@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ['descricao', 'curso', 'disciplina', 'tipo', 'data']
    list_filter = ['curso', 'disciplina', 'tipo']


@admin.register(Frequencia)
class FrequenciaAdmin(admin.ModelAdmin):
    list_display = ['pessoa', 'disciplina', 'curso', 'numero_faltas']
    list_filter = ['curso', 'disciplina']


@admin.register(Ocorrencia)
class OcorrenciaAdmin(admin.ModelAdmin):
    list_display = ['pessoa', 'data', 'curso', 'disciplina']
    search_fields = ['pessoa__nome', 'descricao']
    list_filter = ['curso', 'disciplina']
