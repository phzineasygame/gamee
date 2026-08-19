# BLACKWOOD MASSACRE — VERSÃO PYSCRIPT
# A lógica narrativa abaixo foi preservada; somente a camada Flask/API foi removida.
from js import document, window, Audio, setTimeout
from pyodide.ffi import create_proxy

VICTIMS = {

    "marcus_webb": {
        "nome_completo": "Marcus Webb",
        "idade": 34,
        "papel": "Líder do grupo de agressores",

        "ficha_criminal":
            "Agressão, extorsão e porte de drogas. "
            "Condenado a 2 anos em 2005.",

        "relacao_com_protagonista":
            "Principal responsável por iniciar as agressões e escolher "
            "o protagonista como alvo.",

        "metodo_bullying":
            "Humilhação pública, ameaças, intimidação e agressões.",

        "causa_morte":
            "Ferimentos provocados por faca durante o confronto.",

        "arma": "Faca de cozinha"
    },

    "derek_hale": {
        "nome_completo": "Derek Hale",
        "idade": 35,
        "papel": "Executor físico do grupo",

        "ficha_criminal":
            "Associação criminosa e agressão. "
            "Suspeito de ligação com a máfia local.",

        "relacao_com_protagonista":
            "Responsável pelas agressões físicas e por impedir "
            "que o protagonista escapasse.",

        "metodo_bullying":
            "Espancamentos, ameaças e confinamento.",

        "causa_morte":
            "Traumatismo causado por uma agressão com objeto contundente.",

        "arma": "Corrente de metal"
    },

    "jonathan_keller": {
        "nome_completo": "Jonathan Keller",
        "idade": 33,
        "papel": "Responsável pelas humilhações públicas",

        "ficha_criminal":
            "Extorsão e lesão corporal. Sem condenações.",

        "relacao_com_protagonista":
            "Registrava, espalhava e transformava as humilhações "
            "do protagonista em espetáculo.",

        "metodo_bullying":
            "Humilhação pública, ameaças e intimidação.",

        "causa_morte":
            "Asfixia durante o confronto.",

        "arma": "Corda"
    }
}


# ================================================================
# NOVO JOGO
# ================================================================

def new_game():
    return {

        "player_name": "John Doe",

        # --------------------------------------------------------
        # STATUS
        # --------------------------------------------------------

        "sanity": 100,

        "clues": [],
        "inventory": [],

        "chapter": 0,

        # --------------------------------------------------------
        # CONTROLE DA HISTÓRIA
        # --------------------------------------------------------

        "current_scene": "prologue",

        "ending": None,

        # --------------------------------------------------------
        # INVESTIGAÇÃO
        # --------------------------------------------------------

        "marcus_investigated": False,
        "derek_investigated": False,
        "jonathan_investigated": False,

        "victim_count": 0,

        # --------------------------------------------------------
        # MEMÓRIAS
        # --------------------------------------------------------

        "school_memory_1": False,
        "school_memory_2": False,
        "school_memory_3": False,

        "principal_memory": False,
        "daniel_memory": False,

        "bullying_memories": 0,
        "truth_fragments": 0,

        # --------------------------------------------------------
        # VERDADE
        # --------------------------------------------------------

        "saw_photo": False,
        "heard_tape": False,

        "killer_understood": False,
        "played_as_killer": False,

        # --------------------------------------------------------
        # EXPLORAÇÃO
        # --------------------------------------------------------

        "lake_visited": False,

        # --------------------------------------------------------
        # HORROR
        # --------------------------------------------------------

        "jumpscares": 0,

        # --------------------------------------------------------
        # PROGRESSÃO
        # --------------------------------------------------------

        "memory_level": 0,

        # --------------------------------------------------------
        # FINAL SECRETO
        # --------------------------------------------------------

        "secret_ending_unlocked": False
    }


# ================================================================
# ESTADO LOCAL DO JOGO
# ================================================================

GAME = new_game()

def get_game():
    return GAME

def save_game(game):
    # No PyScript o estado fica diretamente na memória do navegador.
    return game


# ================================================================
# FUNÇÕES AUXILIARES
# ================================================================

def change_sanity(game, amount):

    game["sanity"] = max(
        0,
        min(100, game["sanity"] + amount)
    )


def add_clue(game, clue):

    if clue and clue not in game["clues"]:
        game["clues"].append(clue)


def add_item(game, item):

    if item and item not in game["inventory"]:
        game["inventory"].append(item)


def add_truth(game, amount=1):

    game["truth_fragments"] += amount


def add_memory(game):

    game["bullying_memories"] += 1
    game["memory_level"] += 1


def replace_player_name(text, player_name):
    """Substitui 'protagonista' pelo nome do jogador no texto."""
    if not text or not player_name:
        return text
    return text.replace("protagonista", player_name)


# ================================================================
# CENAS
# ================================================================

SCENES = {

    # ============================================================
    # PRÓLOGO
    # ============================================================

    "prologue": {

        "chapter": "PRÓLOGO — 02:13",

        "location": "CASA DESCONHECIDA",

        "text":
            "Você acorda em um quarto escuro. "
            "Sua cabeça dói. Você não sabe onde está. "
            "Por alguns segundos, tenta lembrar seu próprio nome. "
            "Há um cheiro metálico no ar.",

        "music": "victim_house",

        "choices": [

            {
                "id": "look",
                "text": "Olhar ao redor",
                "next": "blood",
                "sanity": -5
            },

            {
                "id": "remember",
                "text": "Tentar lembrar o que aconteceu",
                "next": "memory",
                "sanity": -10
            },

            {
                "id": "escape",
                "text": "Levantar e procurar uma saída",
                "next": "escape",
                "sanity": -3
            }
        ]
    },


    # ============================================================
    # MEMÓRIA INICIAL
    # ============================================================

    "memory": {

        "chapter": "PRÓLOGO — MEMÓRIA",

        "location": "MEMÓRIA FRAGMENTADA",

        "text":
            "Por um instante, você vê um corredor. "
            "Armários azuis. Um sino distante. "
            "Três adolescentes estão rindo. "
            "Alguém está dizendo para você ficar quieto. "
            "Então a imagem desaparece.",

        "sound": "jumpscare",

        "horror": True,

        "choices": [

            {
                "id": "remember_again",
                "text": "Tentar lembrar novamente",
                "next": "school_memory_1",
                "sanity": -15
            },

            {
                "id": "stop",
                "text": "Parar de pensar nisso",
                "next": "blood",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # SANGUE
    # ============================================================

    "blood": {

        "chapter": "PRÓLOGO — 02:14",

        "location": "QUARTO",

        "text":
            "Você olha para suas mãos. "
            "Há sangue seco nos seus dedos. "
            "Você não consegue lembrar de onde veio.",

        "sound": "knife_stab",

        "horror": True,

        "choices": [

            {
                "id": "floor",
                "text": "Olhar para o chão",
                "next": "body",
                "sanity": -10
            },

            {
                "id": "ignore",
                "text": "Ignorar o sangue",
                "next": "escape",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # PRIMEIRO CORPO
    # ============================================================

    "body": {

        "chapter": "PRÓLOGO — 02:15",

        "location": "SALA",

        "text":
            "Ao lado da cama existe um corpo. "
            "O rosto está parcialmente escondido pela sombra. "
            "Uma das mãos permanece fechada, como se tivesse "
            "tentado agarrar alguma coisa antes de morrer.",

        "horror": True,

        "choices": [

            {
                "id": "examine",
                "text": "Examinar o corpo",
                "next": "victim_marcus",
                "sanity": -10,

                "clue":
                    "A vítima apresenta ferimentos provocados por uma faca."
            },

            {
                "id": "run",
                "text": "Correr para a porta",
                "next": "escape",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # MARCUS — PRIMEIRO CONTATO
    # ============================================================

    "victim_marcus": {

        "chapter": "PRÓLOGO — 02:16",

        "location": "SALA",

        "text":
            "Quando você se aproxima, finalmente reconhece o rosto. "
            "Marcus Webb. "
            "O nome provoca uma sensação estranha. "
            "Você conhece aquele homem. "
            "Mas não sabe de onde.",

        "sound": "knife_stab",

        "horror": True,

        "choices": [

            {
                "id": "knife",
                "text": "Examinar a faca",
                "next": "escape",
                "sanity": -5,

                "item":
                    "Faca encontrada na cena — iniciais M.W."
            },

            {
                "id": "remember",
                "text": "Tentar lembrar quem Marcus era",
                "next": "school_memory_1",
                "sanity": -15
            },

            {
                "id": "leave",
                "text": "Sair da casa",
                "next": "escape",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # FUGA
    # ============================================================

    "escape": {

        "chapter": "FUGA — 02:20",

        "location": "RUA BLACKWOOD",

        "text":
            "Você sai pela porta dos fundos. "
            "Blackwood está quase completamente silenciosa. "
            "As luzes de alguns postes piscam. "
            "Ao longe, a torre da igreja marca duas e vinte da manhã. "
            "Você corre sem saber se está fugindo da casa "
            "ou de alguma coisa dentro da sua própria cabeça.",

        "choices": [

            {
                "id": "run",
                "text": "Continuar correndo",
                "next": "police_call",
                "sanity": 5
            },

            {
                "id": "look_back",
                "text": "Olhar para a casa",
                "next": "police_call",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # DEPARTAMENTO
    # ============================================================

    "police_call": {

        "chapter": "06:42",

        "location": "DEPARTAMENTO DE POLÍCIA",

        "text":
            "O telefone toca. "
            "Uma voz do outro lado informa que houve um homicídio "
            "na Rua Blackwood, 134. "
            "A vítima foi identificada como Marcus Webb. "
            "O detetive responsável pelo caso é Daniel Voss.",

        "sound": "phone_ring",

        "choices": [

            {
                "id": "answer",
                "text": "Atender o telefone",
                "next": "investigation_marcus",
                "sanity": 3
            }
        ]
    },


    # ============================================================
    # INVESTIGAÇÃO MARCUS
    # ============================================================

    "investigation_marcus": {

        "chapter": "CAPÍTULO I — O DETETIVE",

        "location": "CASA DA RUA BLACKWOOD",

        "text":
            "Daniel Voss entra na casa. "
            "Marcus Webb está morto na sala. "
            "A cena parece estranhamente silenciosa. "
            "Não há sinais claros de arrombamento. "
            "Daniel observa o corpo por alguns segundos. "
            "Depois percebe algo familiar na parede.",

        "choices": [

            {
                "id": "body",
                "text": "Examinar o corpo",
                "next": "marcus_file",
                "sanity": -5,

                "clue":
                    "Marcus Webb foi morto durante um confronto."
            },

            {
                "id": "knife",
                "text": "Examinar a arma",
                "next": "marcus_file",
                "sanity": 2,

                "item":
                    "Faca com iniciais M.W."
            },

            {
                "id": "photo",
                "text": "Examinar a fotografia na parede",
                "next": "marcus_photo",
                "sanity": -10,

                "clue":
                    "Uma fotografia antiga mostra Marcus em Blackwood High."
            }
        ]
    },


    # ============================================================
    # FOTOGRAFIA
    # ============================================================

    "marcus_photo": {

        "chapter": "CAPÍTULO I",

        "location": "CASA DE MARCUS",

        "text":
            "A fotografia mostra quatro adolescentes. "
            "Marcus, Derek e Jonathan estão próximos da câmera. "
            "Um quarto garoto aparece no fundo. "
            "O rosto está parcialmente coberto pela sombra. "
            "Daniel segura a fotografia com força. "
            "Ele conhece aquele rosto.",

        "horror": True,

        "choices": [

            {
                "id": "recognize",
                "text": "Tentar reconhecer o garoto",
                "next": "daniel_child_memory",
                "sanity": -10,

                "clue":
                    "Daniel reconheceu o quarto garoto da fotografia."
            },

            {
                "id": "file",
                "text": "Procurar o arquivo escolar",
                "next": "marcus_file"
            }
        ]
    },


    # ============================================================
    # ARQUIVO DE MARCUS
    # ============================================================

    "marcus_file": {

        "chapter": "CAPÍTULO I",

        "location": "SALA DE EVIDÊNCIAS",

        "text":
            "O arquivo antigo de Marcus revela uma sequência "
            "de ocorrências disciplinares registradas em 1998. "
            "A maioria foi arquivada como 'conflitos entre alunos'. "
            "Daniel conhece aquela descrição. "
            "Ele havia usado exatamente essas palavras quando era criança "
            "— antes de perceber que estavam erradas.",

        "choices": [

            {
                "id": "school",
                "text": "Abrir os registros de 1998",
                "next": "school_memory_1",
                "sanity": 3,

                "clue":
                    "Marcus esteve envolvido em vários incidentes escolares em 1998."
            },

            {
                "id": "continue",
                "text": "Continuar investigação",
                "next": "derek_case",
                "sanity": 2,

                "clue":
                    "Marcus não era o único envolvido."
            }
        ]
    },


    # ============================================================
    # DANIEL CRIANÇA — PRIMEIRA MEMÓRIA
    # ============================================================

    "daniel_child_memory": {

        "chapter": "FLASHBACK — 1998",

        "location": "CORREDOR DA BLACKWOOD HIGH",

        "text":
            "Daniel Voss tinha quatorze anos. "
            "Ele atravessa o corredor e encontra o protagonista "
            "sentado sozinho perto do ginásio. "
            "O garoto não olha para ele. "
            "Daniel pergunta se foi Marcus. "
            "Depois de alguns segundos, recebe apenas uma resposta: "
            "'Não adianta.'",

        "horror": True,

        "choices": [

            {
                "id": "help",
                "text": "Daniel decide contar ao diretor",
                "next": "principal_memory_1",
                "sanity": -5
            },

            {
                "id": "stay",
                "text": "Daniel permanece com ele",
                "next": "principal_memory_1",
                "sanity": -5
            }
        ]
    },

# ============================================================
# REGISTROS DE 1998 — PRIMEIRA MEMÓRIA
# ============================================================

"school_memory_1": {

    "chapter": "FLASHBACK — 1998",

    "location": "ARQUIVO DA BLACKWOOD HIGH",

    "text":
        "Daniel abre os registros escolares de 1998. "
        "As páginas estão amareladas e algumas ocorrências foram "
        "apagadas ou arquivadas de forma incompleta. "
        "O nome de Marcus Webb aparece várias vezes. "
        "Derek Hale e Jonathan Keller também aparecem nos registros. "
        "Quase todas as ocorrências foram classificadas como "
        "'conflitos entre alunos'. "
        "Daniel continua lendo e encontra uma anotação que não deveria "
        "estar ali. "
        "O nome do protagonista aparece como vítima.",

    "horror": True,

    "choices": [

        {
            "id": "continue",
            "text": "Continuar lendo os registros",
            "next": "daniel_child_memory",
            "sanity": -10,

            "clue":
                "Os registros de 1998 identificam o protagonista como vítima dos incidentes."
        },

        {
            "id": "remember",
            "text": "Tentar lembrar daquela época",
            "next": "principal_memory_1",
            "sanity": -15,

            "clue":
                "Os registros mostram que Daniel tentou denunciar os incidentes em 1998."
        }
    ]
},

    # ============================================================
    # PRIMEIRA IDA AO DIRETOR
    # ============================================================

    "principal_memory_1": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DO DIRETOR",

        "text":
            "Daniel bate na porta. "
            "O diretor manda entrar. "
            "Daniel explica o que viu. "
            "Fala de Marcus, Derek e Jonathan. "
            "O diretor ouve em silêncio. "
            "Depois pergunta se Daniel tem certeza.",

        "choices": [

            {
                "id": "insist",
                "text": "Daniel insiste",
                "next": "principal_response_1",
                "sanity": -5
            }
        ]
    },


    "principal_response_1": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DO DIRETOR",

        "text":
            "O diretor promete conversar com os alunos. "
            "Daniel acredita que alguma coisa finalmente vai mudar. "
            "Mas, quando sai da sala, encontra Marcus no corredor. "
            "Marcus apenas sorri.",

        "choices": [

            {
                "id": "return",
                "text": "Voltar para a sala",
                "next": "derek_case"
            }
        ]
    },


    # ============================================================
    # DEREK
    # ============================================================

    "derek_case": {

        "chapter": "CAPÍTULO II — SEGUNDA VÍTIMA",

        "location": "BLACKWOOD LAKE",

        "text":
            "Dias depois do assassinato de Marcus, "
            "uma segunda ocorrência leva Daniel até Blackwood Lake. "
            "A estrada termina diante de uma antiga casa de madeira. "
            "Há uma única luz acesa no interior.",

        "music": "lake_ambient",

        "choices": [

            {
                "id": "enter",
                "text": "Entrar na casa",
                "next": "derek_body",
                "sanity": -5
            },

            {
                "id": "window",
                "text": "Observar pela janela",
                "next": "derek_body",
                "sanity": -3
            },

            {
                "id": "wait",
                "text": "Aguardar reforço fora da casa",
                "next": "derek_body",
                "sanity": 4
            }
        ]
    },


    # ============================================================
    # CORPO DE DEREK
    # ============================================================

    "derek_body": {

        "chapter": "BLACKWOOD LAKE — 23:48",

        "location": "CASA DO LAGO",

        "text":
            "A casa está silenciosa. "
            "Derek Hale está morto no chão. "
            "Perto dele existe uma corrente de metal. "
            "Daniel olha para o objeto e sente uma lembrança surgir. "
            "Não da investigação. "
            "Da escola.",

        "sound": "jumpscare",

        "horror": True,

        "choices": [

            {
                "id": "examine",
                "text": "Examinar a cena",
                "next": "derek_memory",
                "sanity": -15,

                "clue":
                    "Derek Hale foi morto durante um confronto envolvendo uma corrente.",

                "item":
                    "Corrente encontrada na casa do lago"
            },

            {
                "id": "leave",
                "text": "Sair imediatamente",
                "next": "derek_memory",
                "sanity": -5
            }
        ]
    },


    # ============================================================
    # MEMÓRIA DO DEPÓSITO
    # ============================================================

    "derek_memory": {

        "chapter": "FLASHBACK — 1998",

        "location": "DEPÓSITO DA ESCOLA",

        "text":
            "O protagonista está preso dentro de um pequeno depósito. "
            "Derek está diante da porta. "
            "Marcus ri no corredor. "
            "Jonathan observa tudo. "
            "O protagonista pede para sair. "
            "Ninguém responde.",

        "horror": True,

        "choices": [

            {
                "id": "continue",
                "text": "Continuar lembrando",
                "next": "daniel_memory_2",
                "sanity": -15
            }
        ]
    },


    # ============================================================
    # DANIEL SALVA O PROTAGONISTA
    # ============================================================

    "daniel_memory_2": {

        "chapter": "FLASHBACK — 1998",

        "location": "CORREDOR DA ESCOLA",

        "text":
            "Daniel encontra a porta fechada. "
            "Ele ouve alguém lá dentro. "
            "Abre a porta e encontra o protagonista sentado no chão. "
            "Daniel pergunta se ele está machucado. "
            "O garoto não responde. "
            "Daniel percebe que alguma coisa mudou.",

        "choices": [

            {
                "id": "principal",
                "text": "Daniel decide voltar ao diretor",
                "next": "principal_memory_2",
                "sanity": -5
            },

            {
                "id": "safe",
                "text": "Sair do corredor com Daniel, para um local seguro",
                "next": "principal_response_2",
                "sanity": 8,

                "clue":
                    "Daniel sempre esteve lá para ajudar."
            }
        ]
    },


    # ============================================================
    # SEGUNDA IDA AO DIRETOR
    # ============================================================

    "principal_memory_2": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DO DIRETOR",

        "text":
            "Daniel bate novamente na porta. "
            "Desta vez está irritado. "
            "Ele diz que os três vão fazer algo pior. "
            "O diretor pede calma. "
            "Diz que são apenas adolescentes. "
            "Daniel responde: "
            "'Não. Eles sabem exatamente o que estão fazendo.'",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "principal_response_2",
                "sanity": -5
            },

            {
                "id": "leave",
                "text": "Deixar a sala e desabafar com Daniel",
                "next": "principal_response_2",
                "sanity": 5,

                "clue":
                    "Daniel não estava sozinho nessa história."
            }
        ]
    },


    "principal_response_2": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DO DIRETOR",

        "text":
            "O diretor diz que conversará novamente com os alunos. "
            "Daniel sai da sala. "
            "No corredor, encontra Marcus, Derek e Jonathan. "
            "Os três observam Daniel em silêncio. "
            "Ele percebe que eles sabem o que ele fez.",

        "choices": [

            {
                "id": "return",
                "text": "Voltar para a memória",
                "next": "jonathan_case"
            }
        ]
    },


    # ============================================================
    # JONATHAN
    # ============================================================

    "jonathan_case": {

        "chapter": "CAPÍTULO III — TERCEIRA VÍTIMA",

        "location": "APARTAMENTO DE JONATHAN",

        "text":
            "Jonathan Keller é encontrado morto em seu apartamento. "
            "Diferente das duas primeiras cenas, há objetos espalhados "
            "por todo o lugar. "
            "Fotografias antigas cobrem uma parede. "
            "Daniel reconhece a escola antes mesmo de chegar perto.",

        "horror": True,

        "choices": [

            {
                "id": "photos",
                "text": "Examinar as fotografias",
                "next": "jonathan_photos",
                "sanity": -10,

                "clue":
                    "Jonathan guardava fotografias dos anos de escola."
            },

            {
                "id": "tape",
                "text": "Procurar uma gravação",
                "next": "jonathan_tape",
                "sanity": -15
            },

            {
                "id": "assess",
                "text": "Analisar a cena cuidadosamente",
                "next": "jonathan_photos",
                "sanity": 3,

                "clue":
                    "Jonathan não era apenas um espectador, era documentador."
            }
        ]
    },


    # ============================================================
    # FOTOGRAFIAS
    # ============================================================

    "jonathan_photos": {

        "chapter": "CAPÍTULO III",

        "location": "APARTAMENTO DE JONATHAN",

        "text":
            "Entre dezenas de fotografias existe uma imagem da turma de 1998. "
            "Marcus, Derek e Jonathan aparecem no centro. "
            "Daniel aparece alguns metros atrás. "
            "E, no canto da imagem, está o protagonista. "
            "A fotografia parece banal. "
            "Até Daniel perceber a expressão no rosto do garoto.",

        "choices": [

            {
                "id": "look",
                "text": "Olhar novamente",
                "next": "school_memory_3",
                "sanity": -15,

                "clue":
                    "A fotografia confirma que Daniel e o protagonista estudavam juntos."
            }
        ]
    },


    # ============================================================
    # FITA
    # ============================================================

    "jonathan_tape": {

        "chapter": "CAPÍTULO III",

        "location": "APARTAMENTO DE JONATHAN",

        "text":
            "Daniel encontra uma fita cassete antiga. "
            "Ele coloca a gravação em um aparelho encontrado na sala. "
            "Primeiro, apenas ruído. "
            "Depois surgem vozes adolescentes. "
            "Risadas. "
            "Passos. "
            "A voz de Jonathan. "
            "Daniel reconhece o lugar imediatamente.",

        "sound": "jumpscare",

        "horror": True,

        "choices": [

            {
                "id": "listen",
                "text": "Ouvir a gravação inteira",
                "next": "school_memory_3",
                "sanity": -20,

                "clue":
                    "A gravação confirma que Jonathan registrava as humilhações.",

                "item":
                    "Fita cassete de 1998"
            }
        ]
    },


    # ============================================================
    # TERCEIRA MEMÓRIA
    # ============================================================

    "school_memory_3": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DE AULA",

        "text":
            "A memória retorna com mais clareza. "
            "O protagonista está sentado sozinho. "
            "Jonathan entra com uma pequena câmera. "
            "Marcus aparece atrás dele. "
            "Derek fecha a porta. "
            "Daniel está do lado de fora do corredor. "
            "Ele ouve a confusão, mas não consegue chegar a tempo.",

        "horror": True,

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "principal_memory_3",
                "sanity": -15
            }
        ]
    },


    # ============================================================
    # TERCEIRA IDA AO DIRETOR
    # ============================================================

    "principal_memory_3": {

        "chapter": "FLASHBACK — 1998",

        "location": "SALA DO DIRETOR",

        "text":
            "Daniel entra pela terceira vez na sala do diretor. "
            "Ele está desesperado. "
            "Diz que aquilo não vai parar. "
            "O diretor chama Marcus, Derek e Jonathan. "
            "Os três negam tudo. "
            "Marcus permanece calmo. "
            "Derek não diz nada. "
            "Jonathan simplesmente afirma que o protagonista inventou tudo.",

        "choices": [

            {
                "id": "remember",
                "text": "Lembrar do que aconteceu depois",
                "next": "school_departure",
                "sanity": -15
            }
        ]
    },


    # ============================================================
    # O PROTAGONISTA DEIXA BLACKWOOD
    # ============================================================

    "school_departure": {

        "chapter": "FLASHBACK — 1998",

        "location": "SAÍDA DA ESCOLA",

        "text":
            "Não houve expulsão. "
            "Não houve polícia. "
            "Não houve justiça. "
            "Apenas uma advertência. "
            "Daniel observa o protagonista deixar a escola sozinho. "
            "É a última vez que o vê durante muitos anos.",

        "choices": [

            {
                "id": "continue",
                "text": "Voltar ao presente",
                "next": "truth_reveal",
                "sanity": -10
            }
        ]
    },


    # ============================================================
    # VERDADE
    # ============================================================

    "truth_reveal": {

        "chapter": "CAPÍTULO IV — A VERDADE",

        "location": "DELEGACIA",

        "text":
            "Daniel coloca as três fotografias lado a lado. "
            "Marcus. Derek. Jonathan. "
            "Os três estavam envolvidos nos acontecimentos de 1998. "
            "Os três retornaram a Blackwood antes de morrer. "
            "Daniel finalmente entende o padrão. "
            "O quarto garoto da fotografia também voltou.",

        "horror": True,

        "choices": [

            {
                "id": "accept",
                "text": "Aceitar a verdade",
                "next": "killer_reveal",
                "sanity": -20
            }
        ]
    },


    # ============================================================
    # REVELAÇÃO DO ASSASSINO
    # ============================================================

    "killer_reveal": {

        "chapter": "CAPÍTULO IV — O ASSASSINO",

        "location": "APARTAMENTO",

        "text":
            "Você está sentado no chão. "
            "Agora entende por que os nomes pareciam familiares. "
            "Agora entende por que o sangue estava nas suas mãos. "
            "Agora entende por que as memórias voltavam sempre que "
            "alguém mencionava Blackwood. "
            "Marcus. Derek. Jonathan. "
            "Você matou os três.",

        "music": "victim_house",

        "horror": True,

        "choices": [

            {
                "id": "remember_marcus",
                "text": "Lembrar de Marcus",
                "next": "kill_memory_marcus",
                "sanity": -20
            }
        ]
    },


    # ============================================================
    # MEMÓRIA DA MORTE DE MARCUS
    # ============================================================

    "kill_memory_marcus": {

        "chapter": "MEMÓRIA — MARCUS",

        "location": "CASA DA RUA BLACKWOOD",

        "text":
            "Marcus está diante de você. "
            "No começo, ele não reconhece seu rosto. "
            "Então percebe quem você é. "
            "O sorriso desaparece. "
            "Você pergunta se ele lembra da escola. "
            "Marcus tenta negar. "
            "Mas o silêncio dele responde por ele. "
            "A memória termina no instante em que você perde o controle.",

        "horror": True,

        "choices": [

            {
                "id": "derek",
                "text": "Lembrar de Derek",
                "next": "kill_memory_derek",
                "sanity": -20
            }
        ]
    },


    # ============================================================
    # MEMÓRIA DA MORTE DE DEREK
    # ============================================================

    "kill_memory_derek": {

        "chapter": "MEMÓRIA — DEREK",

        "location": "BLACKWOOD LAKE",

        "text":
            "Derek reconhece você imediatamente. "
            "Ele olha para a corrente no chão. "
            "Depois olha para você. "
            "Ele entende por que você veio. "
            "Você pergunta se ele lembra do depósito. "
            "Derek não responde. "
            "A memória se fragmenta quando o confronto começa.",

        "horror": True,

        "choices": [

            {
                "id": "jonathan",
                "text": "Lembrar de Jonathan",
                "next": "kill_memory_jonathan",
                "sanity": -20
            }
        ]
    },


    # ============================================================
    # MEMÓRIA DA MORTE DE JONATHAN
    # ============================================================

    "kill_memory_jonathan": {

        "chapter": "MEMÓRIA — JONATHAN",

        "location": "APARTAMENTO DE JONATHAN",

        "text":
            "Jonathan tenta rir. "
            "Ele pergunta se você voltou por causa de 1998. "
            "Você responde que nunca conseguiu sair daquela época. "
            "Jonathan percebe que não está diante do garoto assustado "
            "que conhecia. "
            "A gravação continua tocando ao fundo. "
            "A memória termina em silêncio.",

        "horror": True,

        "choices": [

            {
                "id": "accept",
                "text": "Aceitar que você matou os três",
                "next": "confrontation",
                "sanity": -20
            }
        ]
    },


    # ============================================================
    # CONFRONTO FINAL
    # ============================================================

    "confrontation": {

        "chapter": "CAPÍTULO V — CONFRONTO",

        "location": "BLACKWOOD HIGH — 02:17",

        "text":
            "Daniel encontra você dentro da antiga escola. "
            "Os corredores estão abandonados. "
            "As mesmas paredes de 1998 ainda estão ali. "
            "Daniel entra na antiga sala do diretor. "
            "Você está sentado atrás da mesa. "
            "Ele aponta a arma, mas não atira.",

        "choices": [

            {
                "id": "arrest",
                "text": "Esperar que Daniel o prenda",
                "next": "justice",
                "sanity": 10
            },

            {
                "id": "calm",
                "text": "Conversar com Daniel",
                "next": "tragedy",
                "sanity": -10
            },

            {
                "id": "violence",
                "text": "Reagir violentamente",
                "next": "violence"
            }
        ]
    },


    # ============================================================
    # FINAL JUSTIÇA
    # ============================================================

    "justice": {

        "chapter": "FIM — JUSTIÇA",

        "location": "BLACKWOOD HIGH",

        "text":
            "Daniel se aproxima lentamente. "
            "Você não resiste quando ele coloca as algemas. "
            "Por alguns segundos, nenhum dos dois fala. "
            "Então você pergunta: "
            "'Agora alguém vai acreditar em mim?' "
            "Daniel responde: "
            "'Agora vão.' "
            "A polícia leva você para fora da escola.",

        "music": "ending_theme",

        "ending": "JUSTIÇA",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "thanks"
            }
        ]
    },


    # ============================================================
    # FINAL TRAGÉDIA
    # ============================================================

    "tragedy": {

        "chapter": "FIM — TRAGÉDIA",

        "location": "BLACKWOOD HIGH",

        "text":
            "Daniel tenta se aproximar. "
            "Mas as memórias começam a se misturar. "
            "1998. "
            "Marcus. "
            "Derek. "
            "Jonathan. "
            "A sala do diretor. "
            "Daniel criança. "
            "Tudo acontece ao mesmo tempo. "
            "A tela escurece antes que seja possível entender "
            "o que aconteceu.",

        "sound": "jumpscare",

        "music": "ending_theme",

        "ending": "TRAGÉDIA",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "thanks"
            }
        ]
    },


    # ============================================================
    # FINAL VIOLÊNCIA
    # ============================================================

    "violence": {

        "chapter": "FIM — VIOLÊNCIA",

        "location": "BLACKWOOD HIGH",

        "text":
            "A conversa termina. "
            "Daniel tenta reagir. "
            "Os dois entram em confronto. "
            "A tela corta antes de mostrar o resultado. "
            "Depois, apenas sirenes. "
            "A antiga fotografia da turma de 1998 permanece sobre "
            "a mesa do diretor.",

        "sound": "jumpscare",

        "music": "ending_theme",

        "ending": "VIOLÊNCIA",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "thanks"
            }
        ]
    },


    # ============================================================
    # FINAL SECRETO
    # ============================================================

    "secret_ending": {

        "chapter": "FIM — VOCÊ DEVIA TER ABERTO A PORTA",

        "location": "BLACKWOOD HIGH — 03:03",

        "text":
            "Daniel retorna sozinho à escola. "
            "Ele entra na antiga sala do diretor. "
            "A porta está aberta. "
            "Sobre a mesa existe a fotografia da turma de 1998. "
            "Atrás dela há uma frase escrita à mão: "
            "'Eu só queria que alguém tivesse acreditado.' "
            "Daniel fecha os olhos. "
            "Pela primeira vez em quase trinta anos, "
            "ele admite em voz alta que falhou.",

        "music": "ending_theme",

        "ending": "VOCÊ DEVIA TER ABERTO A PORTA",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "secret_after"
            }
        ]
    },


    "secret_after": {

        "chapter": "ARQUIVO ENCERRADO",

        "location": "BLACKWOOD",

        "text":
            "1998 — INCIDENTES ESCOLARES. "
            "2005 — PRIMEIRO REGISTRO CRIMINAL. "
            "AGORA — TRÊS MORTES. "
            "O arquivo é fechado. "
            "Mas algumas histórias não terminam quando a polícia "
            "encerra uma investigação.",

        "music": "ending_theme",

        "ending": "ARQUIVO ENCERRADO",

        "choices": [

            {
                "id": "continue",
                "text": "Continuar",
                "next": "thanks"
            }
        ]
    },


    # ============================================================
    # AGRADECIMENTO
    # ============================================================

    "thanks": {

        "chapter": "FIM",

        "location": "BLACKWOOD",

        "text":
            "Obrigado por jogar Blackwood Massacre.",

        "music": "ending_theme",

        "ending": None,

        "choices": [

            {
                "id": "restart",
                "text": "Jogar novamente",
                "next": "prologue"
            },

            {
                "id": "quit",
                "text": "Sair do jogo",
                "next": None
            }
        ]
    }
}


# ================================================================
# SERIALIZAÇÃO DE CENA
# ================================================================

def get_scene(scene_id, game):

    scene = SCENES.get(scene_id)

    if not scene:
        return None

    player_name = game.get("player_name", "protagonista")

    result = {

        "id": scene_id,

        "chapter": scene.get("chapter", ""),

        "location": scene.get("location", ""),

        "text": replace_player_name(scene.get("text", ""), player_name),

        "music": scene.get("music"),

        "sound": scene.get("sound"),

        "horror": scene.get("horror", False),

        "ending": scene.get("ending"),

        "choices": []
    }

    for choice in scene.get("choices", []):

        result["choices"].append({

            "id": choice["id"],

            "text": replace_player_name(choice["text"], player_name),

            "sanity": choice.get("sanity", 0),

            "clue": choice.get("clue"),

            "item": choice.get("item"),

            "next": choice.get("next"),

            "sound": choice.get("sound"),

            "music": choice.get("music")
        })

    return result


# ================================================================
# ATUALIZAÇÃO DE FLAGS
# ================================================================

def update_progress(game, next_scene):

    # ------------------------------------------------------------
    # EXPLORAÇÃO
    # ------------------------------------------------------------

    if next_scene == "derek_case":

        game["lake_visited"] = True


    # ------------------------------------------------------------
    # MEMÓRIAS
    # ------------------------------------------------------------

    if next_scene == "school_memory_1":

        game["school_memory_1"] = True

        if game["memory_level"] < 1:
            add_memory(game)

        add_truth(game)


    if next_scene == "principal_memory_1":

        game["principal_memory"] = True

        add_truth(game)


    if next_scene == "derek_memory":

        game["school_memory_2"] = True

        if game["memory_level"] < 2:
            add_memory(game)

        add_truth(game)


    if next_scene == "daniel_memory_2":

        game["daniel_memory"] = True

        add_truth(game)


    if next_scene == "principal_memory_2":

        game["principal_memory"] = True

        add_truth(game)


    if next_scene == "school_memory_3":

        game["school_memory_3"] = True

        if game["memory_level"] < 3:
            add_memory(game)

        add_truth(game)


    if next_scene == "principal_memory_3":

        game["principal_memory"] = True

        add_truth(game)


    # ------------------------------------------------------------
    # INVESTIGAÇÃO
    # ------------------------------------------------------------

    if next_scene == "marcus_file":

        game["marcus_investigated"] = True


    if next_scene == "derek_body":

        game["derek_investigated"] = True


    if next_scene == "jonathan_case":

        game["jonathan_investigated"] = True


    # ------------------------------------------------------------
    # FOTO
    # ------------------------------------------------------------

    if next_scene == "marcus_photo":

        game["saw_photo"] = True


    # ------------------------------------------------------------
    # FITA
    # ------------------------------------------------------------

    if next_scene == "jonathan_tape":

        game["heard_tape"] = True


    # ------------------------------------------------------------
    # ASSASSINO
    # ------------------------------------------------------------

    if next_scene == "killer_reveal":

        game["played_as_killer"] = True
        game["killer_understood"] = True
        game["chapter"] = 4


    # ------------------------------------------------------------
    # VÍTIMAS
    # ------------------------------------------------------------

    if next_scene == "killer_reveal":

        game["victim_count"] = 3


    # ------------------------------------------------------------
    # FINAIS
    # ------------------------------------------------------------

    if next_scene in SCENES:

        ending = SCENES[next_scene].get("ending")

        if ending:

            game["ending"] = ending


    # ------------------------------------------------------------
    # HORROR
    # ------------------------------------------------------------

    if next_scene in SCENES:

        scene = SCENES[next_scene]

        if (
            scene.get("horror")
            or scene.get("sound") == "jumpscare"
        ):

            game["jumpscares"] += 1


# ================================================================
# FINAL SECRETO
# ================================================================

def can_unlock_secret(game):

    return (

        game["truth_fragments"] >= 7

        and game["bullying_memories"] >= 3

        and game["saw_photo"]

        and game["heard_tape"]

        and game["school_memory_1"]

        and game["school_memory_2"]

        and game["school_memory_3"]
    )




# ================================================================
# PYSCRIPT — INTERFACE DO NAVEGADOR
# ================================================================

AUDIO_MUSIC = {
    "victim_house": "assets/trilha.mp3",
    "lake_ambient": "assets/trilha.mp3",
    "title_theme": "assets/trilha.mp3",
    "ending_theme": "assets/trilha.mp3",
}

AUDIO_SFX = {
    "phone_ring": "assets/trilha.mp3",
    "knife_stab": "assets/trilha.mp3",
    "jumpscare": "assets/trilha.mp3",
}

# Imagens por localização. Se você ainda tiver apenas floresta.jpg,
# ela funciona como imagem padrão até você adicionar outras imagens.
IMAGE_BY_LOCATION = {
    "CASA DESCONHECIDA": "assets/floresta.jpg",
    "RUA BLACKWOOD": "assets/floresta.jpg",
    "DEPARTAMENTO DE POLÍCIA": "assets/floresta.jpg",
    "CENA DO CRIME": "assets/floresta.jpg",
    "SALA DE EVIDÊNCIAS": "assets/floresta.jpg",
    "ESCOLA BLACKWOOD": "assets/floresta.jpg",
    "BLACKWOOD LAKE": "assets/floresta.jpg",
    "CASA DO LAGO": "assets/floresta.jpg",
    "APARTAMENTO": "assets/floresta.jpg",
    "MENTE": "assets/floresta.jpg",
    "CASA DO SUSPEITO": "assets/floresta.jpg",
    "BLACKWOOD": "assets/floresta.jpg",
}

music = None
sound_audio = None
music_enabled = True
sound_enabled = True
current_scene_id = "prologue"


def el(element_id):
    return document.getElementById(element_id)


def set_text(element_id, text):
    node = el(element_id)
    if node is not None:
        node.textContent = str(text)


def mostrar_imagem(caminho):
    """Mostra a imagem da cena usando um elemento criado pelo PyScript."""
    panel = el("scene-image")
    if panel is None:
        return
    panel.innerHTML = ""
    img = document.createElement("img")
    img.src = caminho
    img.alt = "Imagem da cena"
    img.className = "scene-image"
    panel.appendChild(img)


def tocar_audio(caminho):
    """Inicia áudio HTML5. O navegador pode exigir interação do usuário."""
    global music
    parar_audio()
    if not music_enabled:
        return
    music = Audio.new(caminho)
    music.loop = True
    music.volume = 0.35
    promise = music.play()
    # O navegador pode rejeitar autoplay; o botão de música permite tentar novamente.
    try:
        promise.catch(create_proxy(lambda err: None))
    except Exception:
        pass


def parar_audio():
    global music
    if music is not None:
        try:
            music.pause()
            music.currentTime = 0
        except Exception:
            pass
    music = None


def tocar_efeito(caminho):
    global sound_audio
    if not sound_enabled:
        return
    try:
        sound_audio = Audio.new(caminho)
        sound_audio.volume = 0.7
        sound_audio.play()
    except Exception:
        pass


def mostrar_transicao(titulo, duracao=2000):
    overlay = el("transition-overlay")
    title = el("transition-title")
    if overlay is None or title is None:
        return
    title.textContent = titulo
    overlay.classList.remove("hidden")
    overlay.classList.add("show")

    def hide(_=None):
        overlay.classList.remove("show")
        overlay.classList.add("hidden")
    setTimeout(create_proxy(hide), duracao)


def atualizar_status(game):
    set_text("sanity-value", f'{game["sanity"]}%')
    set_text("clue-count", len(game["clues"]))
    set_text("inventory-count", len(game["inventory"]))
    set_text("player-name", game.get("player_name", "John Doe"))

    bar = el("sanity-bar")
    if bar is not None:
        bar.style.width = f'{game["sanity"]}%'


def type_text(text, speed=30):
    """Efeito de máquina de escrever sem alterar o texto original."""
    node = el("story-text")
    if node is None:
        return
    node.textContent = ""
    # Para evitar bloquear o navegador, o texto é revelado progressivamente.
    index = {"value": 0}

    def tick(_=None):
        i = index["value"]
        if i >= len(text):
            return
        node.textContent += text[i]
        index["value"] += 1
        setTimeout(create_proxy(tick), speed)
    tick()


def mostrar_notificacao(element_id, text_id, texto):
    if not texto:
        return
    box = el(element_id)
    target = el(text_id)
    if box is None or target is None:
        return
    target.textContent = texto
    box.classList.remove("hidden")
    setTimeout(create_proxy(lambda _: box.classList.add("hidden")), 3500)


def mostrar_escolhas(scene):
    container = el("choices")
    if container is None:
        return
    container.innerHTML = ""

    for index, choice in enumerate(scene.get("choices", []), 1):
        button = document.createElement("button")
        button.className = "choice-button"

        number = document.createElement("span")
        number.className = "choice-number"
        number.textContent = f"[{index}]"
        button.appendChild(number)
        button.appendChild(document.createTextNode(" " + choice.get("text", "ESCOLHER")))

        def click_handler(event, choice_id=choice["id"]):
            selecionar_escolha(choice_id)
        button.addEventListener("click", create_proxy(click_handler))
        container.appendChild(button)


def mostrar_cena(scene):
    global current_scene_id
    if not scene:
        return

    current_scene_id = scene["id"]
    game = get_game()
    game["current_scene"] = current_scene_id

    set_text("chapter-name", scene.get("chapter", "PRÓLOGO"))
    set_text("location", scene.get("location", "BLACKWOOD"))
    atualizar_status(game)

    # IMAGEM POR CENA
    imagem = IMAGE_BY_LOCATION.get(scene.get("location"), "assets/floresta.jpg")
    mostrar_imagem(imagem)

    # ÁUDIO DE FUNDO
    musica = scene.get("music")
    if musica and music_enabled:
        tocar_audio(AUDIO_MUSIC.get(musica, "assets/trilha.mp3"))

    if scene.get("sound"):
        tocar_efeito(AUDIO_SFX.get(scene["sound"], "assets/trilha.mp3"))

    transition_titles = {
        "CASA DESCONHECIDA": "CASA DESCONHECIDA",
        "RUA BLACKWOOD": "RUA BLACKWOOD",
        "DEPARTAMENTO DE POLÍCIA": "DELEGACIA DE BLACKWOOD",
        "CENA DO CRIME": "CENA DO CRIME",
        "SALA DE EVIDÊNCIAS": "SALA DE EVIDÊNCIAS",
        "ESCOLA BLACKWOOD": "ESCOLA BLACKWOOD - 1998",
        "BLACKWOOD LAKE": "LAGO BLACKWOOD",
        "CASA DO LAGO": "CASA DO LAGO",
        "APARTAMENTO": "APARTAMENTO DO SUSPEITO",
        "MENTE": "DENTRO DA MENTE",
        "CASA DO SUSPEITO": "CASA DO SUSPEITO",
        "BLACKWOOD": "BLACKWOOD",
    }
    if scene.get("location") in transition_titles:
        mostrar_transicao(transition_titles[scene["location"]], 1200)

    type_text(scene.get("text", ""))
    mostrar_escolhas(scene)

    ending = scene.get("ending")
    if ending:
        set_text("save-status", ending)
    else:
        set_text("save-status", "SYSTEM READY")


def selecionar_escolha(choice_id):
    game = get_game()
    current = SCENES.get(game["current_scene"])
    if not current:
        return

    selected = next((c for c in current.get("choices", []) if c["id"] == choice_id), None)
    if selected is None:
        return

    container = el("choices")
    if container is not None:
        for button in container.querySelectorAll("button"):
            button.disabled = True

    set_text("save-status", "PROCESSING...")

    sanity_change = selected.get("sanity", 0)
    if sanity_change:
        change_sanity(game, sanity_change)

    clue = selected.get("clue")
    if clue:
        add_clue(game, clue)
        mostrar_notificacao("clue-notification", "clue-text", clue)

    item = selected.get("item")
    if item:
        add_item(game, item)
        mostrar_notificacao("item-notification", "item-text", item)

    next_scene = selected.get("next")

    if next_scene is None:
        atualizar_status(game)
        parar_audio()
        set_text("save-status", "GAME OVER")
        mostrar_goodbye()
        return

    if next_scene not in SCENES:
        set_text("save-status", f"ERRO: CENA INEXISTENTE: {next_scene}")
        return

    if next_scene == "confrontation" and can_unlock_secret(game):
        game["secret_ending_unlocked"] = True

    update_progress(game, next_scene)
    game["current_scene"] = next_scene
    save_game(game)
    atualizar_status(game)
    mostrar_cena(get_scene(next_scene, game))


def iniciar_jogo(event=None):
    global GAME
    name_input = el("player-name-input")
    name = name_input.value.strip() if name_input is not None else "John Doe"
    if not name:
        name = "John Doe"

    GAME.clear()
    GAME.update(new_game())
    GAME["player_name"] = name
    save_game(GAME)

    title = el("title-screen")
    game_screen = el("game-screen")
    if title is not None:
        title.classList.add("hidden")
    if game_screen is not None:
        game_screen.classList.remove("hidden")

    mostrar_cena(get_scene("prologue", GAME))

    # O navegador pode bloquear autoplay. O clique em INICIAR já é uma interação válida.
    tocar_audio("assets/trilha.mp3")


def resetar_jogo(event=None):
    global GAME
    GAME.clear()
    GAME.update(new_game())
    GAME["player_name"] = "John Doe"
    mostrar_cena(get_scene("prologue", GAME))


def mostrar_instrucoes(event=None):
    el("title-screen").classList.add("hidden")
    el("instructions-screen").classList.remove("hidden")


def voltar_titulo(event=None):
    el("instructions-screen").classList.add("hidden")
    el("title-screen").classList.remove("hidden")


def mostrar_goodbye():
    game_screen = el("game-screen")
    goodbye = el("goodbye-screen")
    if game_screen is not None:
        game_screen.classList.add("hidden")
    if goodbye is not None:
        goodbye.classList.remove("hidden")
    set_text("goodbye-timer", "BLACKWOOD SYSTEM // CONNECTION CLOSED")


def alternar_musica(event=None):
    global music_enabled
    music_enabled = not music_enabled
    button = el("music-button")
    if button is not None:
        button.textContent = "♪ MUSIC: ON" if music_enabled else "♪ MUSIC: OFF"
    if music_enabled:
        scene = SCENES.get(get_game()["current_scene"])
        tocar_audio(AUDIO_MUSIC.get(scene.get("music"), "assets/trilha.mp3") if scene else "assets/trilha.mp3")
    else:
        parar_audio()


def alternar_som(event=None):
    global sound_enabled
    sound_enabled = not sound_enabled
    button = el("sound-button")
    if button is not None:
        button.textContent = "♫ FX: ON" if sound_enabled else "♫ FX: OFF"


def sair_jogo(event=None):
    parar_audio()
    mostrar_goodbye()


def atualizar_relogio(_=None):
    now = window.Date.new()
    hours = str(now.getHours()).zfill(2)
    minutes = str(now.getMinutes()).zfill(2)
    set_text("clock", f"{hours}:{minutes}")
    set_text("game-time", f"{hours}:{minutes}")


def configurar_eventos():
    bindings = {
        "start-button": iniciar_jogo,
        "instructions-button": mostrar_instrucoes,
        "back-button": voltar_titulo,
        "music-button": alternar_musica,
        "sound-button": alternar_som,
        "exit-button": sair_jogo,
    }
    for element_id, callback in bindings.items():
        node = el(element_id)
        if node is not None:
            node.addEventListener("click", create_proxy(callback))

    atualizar_relogio()
    window.setInterval(create_proxy(atualizar_relogio), 1000)

    # Estado inicial.
    atualizar_status(GAME)


configurar_eventos()