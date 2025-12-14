# -*- coding: utf-8 -*-
"""
Created on Mon Feb 27 19:09:49 2023

    Xoel Montes varela: j.montesv@udc.es

"""

import sys

from sly import Lexer

# Se proporciona LogLexer como el analixador léxico de base que debéis completar.
# Podéis implementar lexers adicionales si decidís realizar un análisis léxico condicional.


class LogLexer(Lexer):
    '''
    Lexer base que debéis completar
    '''

    tokens = {  
                'FECHA',
                'MANANA',
                'TARDE',
                'NOCHE',
                'MAQUINA',
                'INI_MENSAJE'
                
            }
    
    ignore = ' \t'
    ignore_pid = r'sshd\[\d+\]'
    
    
    FECHA = r'[a-zA-Z]{3}\s+\d{1,2}'
    
    MANANA = r'(0[8-9]|1[0-5]):(\d{2}):(\d{2})'
    TARDE = r'(1[6-9]|2[0-3]):(\d{2}):(\d{2})'
    NOCHE = r'(0[0-7]):(\d{2}):(\d{2})'
    LINEA = r'\n'    
    
    INI_MENSAJE= r'\:\s+'
    
    MAQUINA = r'[a-zA-Z0-9]+(?=\s+sshd)'
    
    
    def __init__(self):
        
        #Generales
        self.eventos_totales = 0
        
        
        #eventos_por_fecha
        self.dicc_fecha = {}
        
        
        # Por hora
        self.manana = 0 
        self.tarde = 0
        self.noche = 0
        
        #Maquinas
        self.dicc_maquinas = {}
        self.machine = ''
        
        #Mensajes
        self.accepted = 0
        self.failed = 0
        self.no_authorized = 0
        self.otros = 0
        
        #Usuarios
        self.dicc_usuarios = {}
        self.estado = ''
        self.usuario = ''
        self.accepted_usuario = 0
        self.failed_usuario = 0 
        self.no_authorized_usuario = 0
        
        #IP
        self.accepted_a_priv = 0
        self.accepted_b_priv = 0
        self.accepted_c_priv = 0
        self.accepted_a_pub = 0
        self.accepted_b_pub = 0
        self.accepted_c_pub = 0
        
        self.failed_a_priv = 0
        self.failed_b_priv = 0
        self.failed_c_priv = 0
        self.failed_a_pub = 0
        self.failed_b_pub = 0
        self.failed_c_pub = 0
        
        self.no_authorized_a_priv = 0
        self.no_authorized_b_priv = 0
        self.no_authorized_c_priv = 0
        self.no_authorized_a_pub = 0
        self.no_authorized_b_pub = 0
        self.no_authorized_c_pub = 0
        
        self.dicc_ip_a_priv = {}
        self.dicc_ip_a_pub = {}
        self.dicc_ip_b_priv = {}
        self.dicc_ip_b_pub = {}
        self.dicc_ip_c_priv = {}
        self.dicc_ip_c_pub = {}
        self.ip = ''
        
        
    def error(self, t): 
        self.index += 1
        
    def LINEA(self, t):
        self.lineno += 1
        
    def FECHA(self, t):
        
        self.eventos_totales += 1
        
        l = str(t.value)
        l = l.split()
        mes = l[0]
        dia = int(l[1])
        
    
        if mes in self.dicc_fecha.keys():
            if dia < 15:
                self.dicc_fecha[mes]['primera'] += 1
            else:
                self.dicc_fecha[mes]['segunda'] += 1
        
        else:
            if dia < 15:
                self.dicc_fecha[mes] = {'primera': 1, 'segunda': 0}
            else:
                self.dicc_fecha[mes] = {'primera': 0, 'segunda': 1}
                
        l, mes, dia = 0, 0, 0
        
        return t
    
            
    def MANANA(self, t):
        self.manana += 1
        return t
    
    def TARDE(self, t):
        self.tarde += 1
        return t
    
    def NOCHE(self, t):
        self.noche += 1
        return t
    
    def MAQUINA(self, t):
    
        #self.dicc_maquinas.append(t.value)
        machine = t.value
        self.machine = machine
        
        
        if self.machine in self.dicc_maquinas.keys():
            self.dicc_maquinas[self.machine]['count'] += 1
        else:
            
            self.dicc_maquinas[self.machine] = {'count': 1, 'estado': {}}
            
        return t
    
    def INI_MENSAJE(self, t):
        
        self.begin(LogLexer2)
        return t
    
    def print_output(self):
        '''
        Función encargada de mostrar el resultado final tras realizar el análisis léxico.
        Debéis implementarla como consideréis oportuno, mostrando por salida estándar los
        contadores indicados en el enunciado según el formato especificado.
        '''
        
       
        print('# Contadores generales:'
              '\ntotal_eventos, 'f'{lexer.eventos_totales}'
             '\ntotal_aceptados, 'f'{lexer.accepted}'
             '\ntotal_fallidos, 'f'{lexer.failed}'
             '\ntotal_no_autorizados, 'f'{lexer.no_authorized}'
             '\ntotal_otros,'f'{lexer.otros}')
        print('#eventos por fecha')
        for clave, valor in lexer.dicc_fecha.items():
            for clave2, valor2 in valor.items():
                if valor2 != 0:
                    print(clave,",",clave2,',',valor2)
        print('\n#eventos_por_hora:'
            '\nmanana, 'f'{lexer.manana}'
            '\ntarde, 'f'{lexer.tarde}'
            '\nnoche, 'f'{lexer.noche}'
            '\n#eventos_por_maquina:')

        for clave, valor in lexer.dicc_maquinas.items():
            print(clave, ',', valor['count'])
            
        print('\n#eventos_acceptados_por_maquina')
        for clave, valor in lexer.dicc_maquinas.items():
            if 'accepted' in valor['estado'].keys():
                print(clave, ',', valor['estado']['accepted']) 
                
        print('\n#eventos_aceptados_por_usuario')
        for clave, valor in lexer.dicc_usuarios.items():
            if valor['accepted'] != 0 :
                print(clave, ',', valor['accepted']) 
                
        print('\n#eventos_aceptados_por_ip:')
        if lexer.accepted_a_priv != 0:
            print('Clase A, privada,', lexer.accepted_a_priv)
        if lexer.accepted_a_pub != 0:
            print('Clase A, publica,', lexer.accepted_a_pub)
        if lexer.accepted_b_priv != 0:
            print('Clase B, privada,', lexer.accepted_b_priv)
        if lexer.accepted_b_pub != 0:
            print('Clase B, publica,', lexer.accepted_b_pub)
        if lexer.accepted_c_priv != 0:
            print('Clase C, privada,', lexer.accepted_c_priv)
        if lexer.accepted_c_pub != 0:
            print('Clase C, publica,', lexer.accepted_c_pub)
        
                
        print('\n#eventos_fallidos_por_maquina')
        for clave, valor in lexer.dicc_maquinas.items():
            if 'failed' in valor['estado'].keys():
                print(clave, ',', valor['estado']['failed']) 
         
        print('\n#eventos_fallidos_por_usuario')
        for clave, valor in lexer.dicc_usuarios.items():
            if valor['failed'] != 0 :
                print(clave, ',', valor['failed'])
                
        print('\n#eventos_fallidos_por_ip:')
        if lexer.failed_a_priv != 0:
            print('Clase A, privada,', lexer.failed_a_priv)
        if lexer.failed_a_pub != 0:
            print('Clase A, publica,', lexer.failed_a_pub)
        if lexer.failed_b_priv != 0:
            print('Clase B, privada,', lexer.failed_b_priv)
        if lexer.failed_b_pub != 0:
            print('Clase B, publica,', lexer.failed_b_pub)
        if lexer.failed_c_priv != 0:
            print('Clase C, privada,', lexer.failed_c_priv)
        if lexer.failed_c_pub != 0:
            print('Clase C, publica,', lexer.failed_c_pub)

        print('\n#eventos_no_autorizados_por_maquina')
        for clave, valor in lexer.dicc_maquinas.items():
            if 'no_authorized' in valor['estado'].keys():
                print(clave, ',', valor['estado']['no_authorized'])
        
        print('\n#eventos_no_autorizados_por_usuario')
        for clave, valor in lexer.dicc_usuarios.items():
            if valor['no_authorized'] != 0 :
                print(clave, ',', valor['no_authorized'])
                
                    
        print('\n#eventos_no_autorizados_por_ip:')
        if lexer.no_authorized_a_priv != 0:
            print('Clase A, privada,', lexer.no_authorized_a_priv)
        if lexer.no_authorized_a_pub != 0:
            print('Clase A, publica,', lexer.no_authorized_a_pub)
        if lexer.no_authorized_b_priv != 0:
            print('Clase B, privada,', lexer.no_authorized_b_priv)
        if lexer.no_authorized_b_pub != 0:
            print('Clase B, publica,', lexer.no_authorized_b_pub)
        if lexer.no_authorized_c_priv != 0:
            print('Clase C, privada,', lexer.no_authorized_c_priv)
        if lexer.no_authorized_c_pub != 0:
            print('Clase C, publica,', lexer.no_authorized_c_pub)
    

        
        pass
        

class LogLexer2(Lexer):  
    
    tokens = {  
              'ACCEPTED',
              'NOT_AUTHORIZED',
              'FAILED',
              'OTROS'
                
            }
    
    ignore = ' \t'

    
    ACCEPTED = r'Accepted password for'
    NOT_AUTHORIZED = r'Invalid user|Failed password for invalid user'
    FAILED = r'Failed password for'  
    OTROS = r'.+'
    
    def error(self, t): 
        self.index += 1
        
    def ACCEPTED(self, t):
        if 'accepted' in self.dicc_maquinas[self.machine]['estado'].keys():
            self.dicc_maquinas[self.machine]['estado']['accepted'] += 1
            
        else:
            self.dicc_maquinas[self.machine]['estado']['accepted'] = 1
            
        self.accepted += 1
        self.machine = ''
        self.estado = 'accepted'
        
        self.begin(LogLexer3)
        return t
    
    def FAILED(self, t):
        if 'failed' in self.dicc_maquinas[self.machine]['estado'].keys():
            self.dicc_maquinas[self.machine]['estado']['failed'] += 1
            
        else:
            self.dicc_maquinas[self.machine]['estado']['failed'] = 1
        
        self.failed += 1
        self.machine = ''
        self.estado = 'failed'
        
        self.begin(LogLexer3)
        return t
    
    def NOT_AUTHORIZED(self, t):
        if 'no_authorized' in self.dicc_maquinas[self.machine]['estado'].keys():
            self.dicc_maquinas[self.machine]['estado']['no_authorized'] += 1
            
        else:
            self.dicc_maquinas[self.machine]['estado']['no_authorized'] = 1

        self.no_authorized += 1
        self.machine = ''
        self.estado = 'no_authorized'
        
        self.begin(LogLexer3)
        return t
    
    def OTROS(self, t):
        self.otros += 1
        self.begin(LogLexer)
        return t
    
class LogLexer3(Lexer):
    
    tokens = {  
              'USUARIO'
              }
    
    ignore = ' \t'
    
    USUARIO = r'[^\s]+'
    
    def error(self, t): 
        self.index += 1
        
    def USUARIO(self, t):
        
        self.usuario = t.value
        
        
        if self.usuario in self.dicc_usuarios.keys():
            if self.estado == 'accepted':
                self.accepted_usuario += 1
                self.dicc_usuarios[self.usuario]['accepted'] += 1
            
            if self.estado == 'failed':
                self.failed_usuario += 1
                self.dicc_usuarios[self.usuario]['failed'] += 1
            
            if self.estado == 'no_authorized':
                self.no_authorized_usuario += 1
                self.dicc_usuarios[self.usuario]['no_authorized'] += 1
            
        else:
            if self.estado == 'accepted':
                self.accepted_usuario += 1
                self.dicc_usuarios[self.usuario] = {'accepted':1, 'failed':0, 'no_authorized':0}
            
            if self.estado == 'failed':
                self.failed_usuario += 1
                self.dicc_usuarios[self.usuario] = {'accepted':0, 'failed':1, 'no_authorized':0}
                
            if self.estado == 'no_authorized':
                self.no_authorized_usuario += 1
                self.dicc_usuarios[self.usuario] = {'accepted':0, 'failed':0, 'no_authorized':1}
        
        self.begin(LogLexer4)
    
        return t
    
class LogLexer4(Lexer):

    tokens = {'IP', 'LINEA'}
    ignore = ' \t'

    IP = r'\d+\.\d+\.\d+\.\d+'
    LINEA = r'\n+'

    def error(self, t):
        self.index += 1

    def LINEA(self, t):
        self.lineno += 1
        self.begin(LogLexer)
        
    def clasificar_ip(self, ip):
        a, b, c, d = map(int, ip.split('.'))

        if a == 10:
            return 'a', 'priv'
        if a == 172 and 16 <= b <= 31:
            return 'b', 'priv'
        if a == 192 and b == 168:
            return 'c', 'priv'

        if 1 <= a <= 126:
            return 'a', 'pub'
        if 128 <= a <= 191:
            return 'b', 'pub'
        if 192 <= a <= 223:
            return 'c', 'pub'

        return None, None

    def IP(self, t):

        clase, tipo = self.clasificar_ip(t.value)
        if clase is None:
            self.begin(LogLexer)
            return t

        if self.estado == 'accepted':
            setattr(self,
                    f'accepted_{clase}_{tipo}',
                    getattr(self, f'accepted_{clase}_{tipo}') + 1)

        elif self.estado == 'failed':
            setattr(self,
                    f'failed_{clase}_{tipo}',
                    getattr(self, f'failed_{clase}_{tipo}') + 1)

        elif self.estado == 'no_authorized':
            setattr(self,
                    f'no_authorized_{clase}_{tipo}',
                    getattr(self, f'no_authorized_{clase}_{tipo}') + 1)

        self.begin(LogLexer)
        return t

        
       
        
        
    
    
    
    
    
# No debéis modificar el comportamiento de esta sección
if __name__ == '__main__':

    # Inicializa el Lexer principal.
    lexer = LogLexer()
    #lexer2 = LogLexer()
    #lexer3 = LogLexer()
    
    # Lee íntegramente el fichero proporcionado por entrada estándar
    # Windows: Get-Content auth_example.log | python p1.py
    # Unix: python p1.py < auth_example.log
    text = sys.stdin.read()

    tokens = None

    # Procesa los tokens (análisis léxico) y e invoca la función que muestra la salida
    if text:
        tokens = list(lexer.tokenize(text, lineno=0))
        lexer.print_output()
