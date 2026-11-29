# Trinca Builder

App de treino, dieta e incentivo. Cada dia é um triângulo com três lados (treino, dieta e água) e o objetivo é fechar os três.

- **Objetivos:** emagrecer, recomposição (perder gordura e ganhar músculo), ganhar massa, manter e condicionar, e gestação.
- **Treino por nível:** iniciante (corpo todo), intermediário (superiores e inferiores) e avançado (empurrar, puxar e pernas), ajustado aos dias e minutos disponíveis.
- **Corpo:** medidas, % de gordura estimado, plano com calorias e proteína, prazo e projeção semana a semana se seguir o plano à risca.
- **Gestação:** ganho de peso recomendado por semana, dieta por trimestre, treino próprio, dicas e sinais de alerta.
- **Incentivo:** pontos, níveis, sequência de dias, conquistas e coach.
- **Música:** playlists do Spotify por treino.

## Estrutura

| Pasta | O que é |
|---|---|
| `web/trinca.html` | Código-fonte do app (versão publicada no claude.ai). Edite aqui. |
| `www/` | App empacotado no Android. `index.html` é gerado a partir de `web/`. Fontes locais em `www/fonts/`. |
| `android/` | Projeto Android (Capacitor 7). |
| `scripts/build-www.py` | Gera `www/index.html` a partir de `web/trinca.html`. |

## Versão web instalável (iPhone, Android e computador)

Publicada no GitHub Pages pelo GitHub Actions a cada atualização do `main`. No iPhone: abrir no Safari → Compartilhar → Adicionar à Tela de Início. No Android: botão Instalar do próprio app ou menu do Chrome → Instalar app. Funciona offline.

```bash
python3 scripts/build-www.py
python3 scripts/build-pwa.py      # gera pwa/
# publicar: automático pelo GitHub Actions (.github/workflows/pages.yml) a cada push no main
```

## Gerar o APK

Requisitos: Node 20+, JDK 21 e Android SDK (platform 35 e build-tools 35).

```bash
npm install
python3 scripts/build-www.py      # atualiza www/index.html
npx cap sync android
cd android
./gradlew assembleRelease         # APK em android/app/build/outputs/apk/release/
```

Antes de lançar uma versão nova, aumente `versionCode` e `versionName` em `android/app/build.gradle`.

### Assinatura

O APK de release é assinado com a chave `trinca-release.jks`, que **não fica no repositório**. Para assinar, coloque a chave na raiz do projeto e crie `android/keystore.properties`:

```
storeFile=../../trinca-release.jks
storePassword=SUA_SENHA
keyAlias=trinca
keyPassword=SUA_SENHA
```

Sem a mesma chave, o Android não instala a versão nova por cima da antiga.

## Atualização automática do APK

O APK abre pelo carregador `www/index.html`, que escolhe a versão mais nova entre a embutida (`www/app.html`) e a última baixada do GitHub Pages (`app-android.html`). Ao abrir com internet, o app confere se há versão nova, baixa e mostra "Atualização pronta". Os dados continuam no mesmo lugar. Só é preciso um APK novo quando mudar algo nativo (permissões, ícone, nome).

## Conta e nuvem (Firebase)

Login por e-mail e senha no app web e no APK. Projeto Firebase `trinca-builder` (configuração em `firebase-config.json`, que não é segredo). Cada conta guarda seus dados em `users/{uid}` (campo `s`, o estado do app em JSON) e, se a pessoa ligar a opção, fotos comprimidas em `users/{uid}/fotos`. As regras em `firestore.rules` permitem a cada pessoa ler e escrever só os próprios dados; publique-as em Firestore → Regras sempre que mudarem.

## Diferenças entre o link do Claude e o APK

| Recurso | claude.ai | APK |
|---|---|---|
| Dados | Na conta do Claude | No celular, ou na conta Trinca Builder (Firebase) com login |
| Coach | Claude | Offline, a partir dos dados do dia |
| Spotify | Conector: tocando agora, busca e criar playlist | Abre busca e playlists no app do Spotify |

## Aviso

As projeções usam fórmulas padrão (Mifflin-St Jeor, Marinha dos EUA e Institute of Medicine para gestação) e são estimativas. Não substituem acompanhamento médico, nutricional ou pré-natal.
