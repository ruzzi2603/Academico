from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from .models import *


class IndexView(View):
    def get(self, request, *args, **kwargs):
        context = {
            'total_pessoas': Pessoa.objects.count(),
            'total_cursos': Curso.objects.count(),
            'total_matriculas': Matricula.objects.count(),
            'total_disciplinas': Disciplina.objects.count(),
            'total_turmas': Turma.objects.count(),
            'total_avaliacoes': Avaliacao.objects.count(),
            'total_ocorrencias': Ocorrencia.objects.count(),
            'total_instituicoes': InstituicaoEnsino.objects.count(),
        }
        return render(request, 'index.html', context)


class PessoasView(View):
    def get(self, request, *args, **kwargs):
        pessoas = Pessoa.objects.select_related('cidade', 'ocupacao').all()
        return render(request, 'pessoas.html', {'pessoas': pessoas})


class OcupacoesView(View):
    def get(self, request, *args, **kwargs):
        ocupacoes = Ocupacao.objects.all()
        return render(request, 'ocupacoes.html', {'ocupacoes': ocupacoes})


class InstituicoesView(View):
    def get(self, request, *args, **kwargs):
        instituicoes = InstituicaoEnsino.objects.select_related('cidade').all()
        return render(request, 'instituicoes.html', {'instituicoes': instituicoes})


class AreasView(View):
    def get(self, request, *args, **kwargs):
        areas = AreaSaber.objects.all()
        return render(request, 'areas.html', {'areas': areas})


class CursosView(View):
    def get(self, request, *args, **kwargs):
        cursos = Curso.objects.select_related('area_saber', 'instituicao').all()
        return render(request, 'cursos.html', {'cursos': cursos})


class TurmasView(View):
    def get(self, request, *args, **kwargs):
        turmas = Turma.objects.select_related('curso', 'turno').all()
        return render(request, 'turmas.html', {'turmas': turmas})


class DisciplinasView(View):
    def get(self, request, *args, **kwargs):
        disciplinas = Disciplina.objects.select_related('area_saber').all()
        return render(request, 'disciplinas.html', {'disciplinas': disciplinas})


class MatriculasView(View):
    def get(self, request, *args, **kwargs):
        matriculas = Matricula.objects.select_related('pessoa', 'curso', 'instituicao', 'turma').all()
        return render(request, 'matriculas.html', {'matriculas': matriculas})


class AvaliacoesView(View):
    def get(self, request, *args, **kwargs):
        avaliacoes = Avaliacao.objects.select_related('curso', 'disciplina', 'tipo').all()
        return render(request, 'avaliacoes.html', {'avaliacoes': avaliacoes})


class FrequenciasView(View):
    def get(self, request, *args, **kwargs):
        frequencias = Frequencia.objects.select_related('pessoa', 'curso', 'disciplina').all()
        return render(request, 'frequencias.html', {'frequencias': frequencias})


class TurnosView(View):
    def get(self, request, *args, **kwargs):
        turnos = Turno.objects.all()
        return render(request, 'turnos.html', {'turnos': turnos})


class CidadesView(View):
    def get(self, request, *args, **kwargs):
        cidades = Cidade.objects.all()
        return render(request, 'cidades.html', {'cidades': cidades})


class OcorrenciasView(View):
    def get(self, request, *args, **kwargs):
        ocorrencias = Ocorrencia.objects.select_related('pessoa', 'curso', 'disciplina').all()
        return render(request, 'ocorrencias.html', {'ocorrencias': ocorrencias})


class CursoDisciplinasView(View):
    def get(self, request, *args, **kwargs):
        curso_disciplinas = CursoDisciplina.objects.select_related('curso', 'disciplina', 'periodo').all()
        return render(request, 'curso_disciplinas.html', {'curso_disciplinas': curso_disciplinas})


class TiposAvaliacaoView(View):
    def get(self, request, *args, **kwargs):
        tipos = AvaliacaoTipo.objects.all()
        return render(request, 'tipos_avaliacao.html', {'tipos': tipos})
