# Prova de conceito
Controle remoto de modelo 2D por aplicativo móvel via bluetooth e porta COM 

## 1. Windows: 
Talvez seja necessário liberar a execução de scripts no windows com power shell em modo administrador. Escolha sim para todos após o comando:

```bash
Set-ExecutionPolicy RemoteSigned
```

## 2. Instalação: 
Na primeira vez rode em sequência as linhas abaixo na raiz do projeto:

### 2.1 cria um ambiente virtual para a plicação
```bash
python -m venv venv
```

### 2.2 ativa o ambiente   

```bash
venv/Scripts/activate
```

### 2.3 atualiza pip setuptools e whell

```bash
python -m pip install --upgrade pip setuptools wheel
```

### 2.4 instala dependencias

```bash
pip install pygame pyserial
```

## 3. Porta COM:
Crie uma porta COM no computador

## 4. Aplicativo móvel:
Baixe e instale o app `Serial Bluetooth Terminal`. Ou use seu app de preferência.

## 5. Ativar ambiente virtual:
Para execução após instalação rode: 

```bash
venv/Scripts/activate
```

## 6. Bluetooth:
Pareie o PC com o telefone via Bluetooth

## 7. Rode o programa:

```bash
python carro_bluetooth.py
```

## 8. Divirta-se
Conecte no pc pelo app Serial Bluetooth Terminal

Digite UP, DOWN, LEFT ou RIGHT no telefone
