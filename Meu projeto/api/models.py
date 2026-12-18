from django.db import models

# Create your models here.
class Aluno(models.Model):
    id_Aluno = models.AutoField(primary_key=True)
    cpf = models.CharField(max_length=11, unique=True)
    nome = models.CharField(max_length=50, null=False)
    data_nasc = models.DateField(null=False)
    sexo = models.CharField(max_length=1, null=False)
    email = models.EmailField(max_length=11, null=False)
    telefone = models.CharField(max_length=11, null=False)
    bairro = models.CharField(max_length=50, null=False)
    cidade = models.CharField(max_length=50, null=False)
    cep = models.CharField(max_length=8, null=False)
    data_cadastro = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Plano(models.Model):
    id_Plano = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=50, null=False)
    descricao = models.TextField(null=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    duracao_meses = models.IntegerField(null=False)
    frequencia_semanal = models.IntegerField(null=False)
    taxa_matricula = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    data_inicio = models.DateField(null=False)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Professor(models.model):
    id_Professor = models.AutoField(primary_key=True)
    cpf = models.CharField(max_length=11, unique=True)
    nome = models.CharField(max_length=50, null=False)
    data_nasc = models.DateField(null=False)
    sexo = models.CharField(max_length=1, null=False)
    email = models.EmailField(max_length=11, null=False)
    telefone = models.CharField(max_length=11, null=False)
    bairro = models.CharField(max_length=50, null=False)
    cidade = models.CharField(max_length=50, null=False)
    cep = models.CharField(max_length=8, null=False)
    data_contratacao = models.DateField(auto_now_add=True)
    cref = models.CharField(max_length=20, unique=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class matricula(models.Model):
    id_Matricula = models.AutoField(primary_key=True)
    id_aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    id_plano = models.ForeignKey(Plano, on_delete=models.CASCADE)
    data_matricula = models.DateField(auto_now_add=True)
    data_inicio = models.DateField(null=False)
    data_fim = models.DateField(null=False)
    valor_contratado = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    status = models.BooleanField(default=True)
    observacao = models.TextField(null=True)

    def __str__(self):
        return f'Matrícula de {self.id_aluno.nome} no plano {self.id_plano.nome}'


class Ficha_Treino(models.Model):
    id_Ficha = models.AutoField(primary_key=True)
    id_aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    id_professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    data_criacao = models.DateField(auto_now_add=True)
    data_inicio = models.DateField(null=False)
    data_fim = models.DateField(null=False)
    objetivo = models.TextField(null=False)
    observacao = models.TextField(null=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return f'Ficha de treino de {self.id_aluno.nome} criada por {self.id_professor.nome}'


class Exercicio(models.Model):
    id_Exercicio = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=50, null=False)
    descricao = models.TextField(null=True)
    grupo_muscular = models.CharField(max_length=50, null=False)
    equipamento = models.CharField(max_length=50, null=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Pagamento(models.Model):
    id_Pagamento = models.AutoField(primary_key=True)
    id_aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    data_pagamento = models.DateField(auto_now_add=True)
    data_vencimento = models.DateField(null=False)
    valor_original = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    valor_pago = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    data_pagamento_real = models.DateField(null=True)
    status = models.BooleanField(default=True)
    observacao = models.TextField(null=True)

    def __str__(self):
        return f'Exercício {self.id_exercicio.nome} na ficha {self.id_ficha.id_Ficha}'