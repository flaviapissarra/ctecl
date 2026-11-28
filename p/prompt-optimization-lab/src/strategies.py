from dataclasses import dataclass

@dataclass
class PromptStrategy:
    name: str
    template: str

class Strategies:
    ZERO_SHOT = PromptStrategy(
        name="Zero-Shot",
        template="Responda a pergunta de forma factual e concisa.\n\nPergunta: {question}\nResposta:"
    )

    FEW_SHOT = PromptStrategy(
        name="Few-Shot",
        template="""Responda a pergunta seguindo o padrão dos exemplos.

Exemplo 1:
P: Qual a capital da França?
R: Paris.

Exemplo 2:
P: Quem escreveu 'Dom Casmurra'?
R: Machado de Assis.

Pergunta: {question}
Resposta:"""
    )

    CHAIN_OF_THOUGHT = PromptStrategy(
        name="Chain-of-Thought",
        template="Responda a pergunta abaixo. Primeiro, explique seu raciocínio passo a passo. No final, conclua com 'Resposta Final: [sua resposta]'.\n\nPergunta: {question}\n\nRaciocínio:"
    )

    @classmethod
    def get_all(cls) -> list[PromptStrategy]:
        return [cls.ZERO_SHOT, cls.FEW_SHOT, cls.CHAIN_OF_THOUGHT]
