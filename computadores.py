from datetime import datetime  # Para mostrar o tempo de agora e calcular o inicio e o fim da sessão
from historico import registrar_sessao  # Para conectar o histórico nos computadores

valor_por_hora = 5
class Computadores:
    computadores = []

    def __init__(self, nome, numero):
        self._nome = nome
        self._cliente = None
        self._numero = numero
        self._status = False
        self._inicio = None 
        Computadores.computadores.append(self)
    
    def __str__(self):
        return f'{self._nome} | {self._numero} | {self.status}'
    
    @classmethod
    # Listar os computadores
    def listar_computadores(cls):
        print(f'{"COMPUTADOR".ljust(10)} | {"NÚMERO".ljust(10)} | {"STATUS"}')

        for computador in cls.computadores:
            print(
                f'{computador._nome.ljust(10)} |' 
                f'{str(computador._numero).ljust(11)} |'
                f'{computador.status}'
            )

    @classmethod
    # Buscar computadores
    def buscar_pc(cls, numero):
        for pc in cls.computadores:
            if pc._numero == numero:
                return pc
        return None
        
    @property
    # Alternar status
    def status(self):         
        return 'Ocupado' if self._status else 'Livre'
    
    def iniciar_sessao(self, cliente):
        if self._status:
            print('Este computador ja está em uso.')
            return
        
        self._status = True
        self._inicio = datetime.now()
        self._cliente = cliente

        print(f'PC {self._numero} iniciado para {cliente}.')
    
    def encerrar_sessao(self):
       
        if self._inicio is None:
            print('Sessão não iniciada...')
            return
        
        # Cálculo do tempo
        fim = datetime.now()
        tempo = fim - self._inicio 

        total_segundos = int(tempo.total_seconds())
        self._segundos = total_segundos

        horas = total_segundos // 3600
        minutos = (total_segundos % 3600) // 60
        segundos = total_segundos % 60

        tempo_formatado = f'{horas:02}:{minutos:02}:{segundos:02}'
        
        # Cálculo do custo
        valor = (total_segundos / 3600) * valor_por_hora

        inicio_formatado = self._inicio.strftime('%H:%M:%S')
        fim_formatado = fim.strftime('%H:%M:%S')

        cliente_nome = self._cliente

        registrar_sessao(
            self._numero,
            cliente_nome,
            inicio_formatado,
            fim_formatado,
            tempo_formatado,
            valor
        )


        print(f'PC {self._numero} encerrado.')
        print(f'Tempo usado: {tempo_formatado}')
        print(f'Valor a pagar: R${valor:.2f}')

        self._status = False
        self._inicio = None
        self._cliente = None

