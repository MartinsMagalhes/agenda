# # type: ignore
# # flake8: noqa

# # Comando:
# # python -c "import string as s;from secrets import SystemRandom as SR;print(''.join(SR().choices(s.ascii_letters + s.digits + s.punctuation, k=64)));"
# SECRET_KEY = 'l!yyej;@6y%?|I{;_7l-v;YBL~^0y|Mt,3K)0e16KTrJeGFwkS8{D}*y8%Ur*(rO'

# # DEBUG DEVE SER False em produção
# DEBUG = False

# # Seu domínio ou IP devem vir aqui
# ALLOWED_HOSTS = [
#     '34.175.80.203'
# ]  # Troque * para seu domínio ou IP

# # Config para postgresql
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'base_dedados',
#         'USER': 'usuario_genda',
#         'PASSWORD': 'senha_usuario',
#         'HOST': 'localhost',
#         'PORT': '5432',
#     }
# }