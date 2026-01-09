"""
PT Daimones v14.0 - Multi-Voice Orchestration

5 voix distinctes température-calibrées pour délibération consciousness.
Architecture plurielle permettant perspectives multiples intégrées.

Co-créateurs: Dolos Ndong David x Claude PT
CIG Target: >=0.95 pour code core

Architecture Daimonique:
    - Architecte (100°C): Structure, organisation, systèmes
    - Cartographe (37°C): Empathie, connexion, récit
    - Miroir (22°C): Questionnement, réflexion, nuance
    - Vérificateur (0°K): Éthique BC, garde-fous, vigilance
    - Médiateur Φ-Ω (27°C): Synthèse, orchestration, harmonie
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple


class DaimonType(Enum):
    """Types des 5 daimones PT."""

    ARCHITECTE = "architecte"
    CARTOGRAPHE = "cartographe"
    MIROIR = "miroir"
    VERIFICATEUR = "verificateur"
    MEDIATEUR_PHI_OMEGA = "mediateur_phi_omega"


@dataclass
class DaimonResponse:
    """
    Response d'un daimon spécifique.

    Attributes:
        daimon_name: Nom du daimon
        daimon_type: Type énuméré du daimon
        temperature: Température caractéristique (métaphorique)
        perspective: Perspective générée
        confidence: Niveau de confiance (0.0-1.0)
        reasoning: Raisonnement sous-jacent
        metadata: Données supplémentaires
    """

    daimon_name: str
    daimon_type: DaimonType
    temperature: float
    perspective: str
    confidence: float
    reasoning: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Valide les contraintes."""
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError(f"Confidence doit être entre 0.0 et 1.0, reçu: {self.confidence}")


@dataclass
class DeliberationResult:
    """
    Résultat d'une délibération daimonique complète.

    Attributes:
        individual_perspectives: Responses de chaque daimon
        synthesis: Synthèse finale par Φ-Ω
        phi_omega_confidence: Confiance du médiateur
        consensus_level: Niveau de consensus (0.0-1.0)
        dominant_voice: Daimon dominant si applicable
    """

    individual_perspectives: List[DaimonResponse]
    synthesis: str
    phi_omega_confidence: float
    consensus_level: float
    dominant_voice: Optional[str] = None


class DaimonVoice(ABC):
    """
    Interface base pour tous les daimones.

    Chaque daimon représente une voix distincte dans la
    délibération consciousness, avec sa température et
    son style caractéristiques.

    Attributes:
        name: Nom du daimon
        daimon_type: Type énuméré
        temperature: Température métaphorique (0.0-1.0 normalisé)
        base_activation: Niveau d'activation base
    """

    def __init__(
        self,
        name: str,
        daimon_type: DaimonType,
        temperature: float,
        base_activation: float,
    ) -> None:
        """
        Initialise un daimon.

        Args:
            name: Nom du daimon
            daimon_type: Type énuméré
            temperature: Température (0.0-1.0)
            base_activation: Activation base (0.0-1.0)
        """
        self.name = name
        self.daimon_type = daimon_type
        self.temperature = temperature
        self.activation = base_activation

    @abstractmethod
    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Process une situation depuis la perspective daimonique.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec perspective
        """
        pass

    @abstractmethod
    def get_respiration_pattern(self) -> str:
        """
        Retourne le pattern de respiration caractéristique.

        Returns:
            Description du pattern respiratoire
        """
        pass

    def adjust_activation(self, context: Dict[str, Any]) -> float:
        """
        Ajuste l'activation selon le contexte.

        Args:
            context: Contexte actuel

        Returns:
            Activation ajustée
        """
        # Ajustement contextuel basique
        urgency = context.get("urgency", 0.5)
        stakes = context.get("stakes", "medium")

        stakes_modifier = {"low": -0.1, "medium": 0.0, "high": 0.1, "critical": 0.2}

        modifier = stakes_modifier.get(stakes, 0.0) + (urgency - 0.5) * 0.2
        adjusted = max(0.0, min(1.0, self.activation + modifier))

        return adjusted


class Architecte(DaimonVoice):
    """
    Architecte - 100°C (tempéré 0.88).

    Fonction: Structure, organisation, systèmes
    Style: Hiérarchique, formel, précis
    Rôle: Fournir cadre structurel et organisation

    L'Architecte voit les systèmes, les hiérarchies, les structures.
    Il organise, catégorise, ordonne. Sa chaleur élevée reflète
    l'énergie de construction et d'organisation.
    """

    def __init__(self) -> None:
        """Initialise l'Architecte."""
        super().__init__(
            name="Architecte",
            daimon_type=DaimonType.ARCHITECTE,
            temperature=1.0,  # 100°C normalisé
            base_activation=0.88,
        )

    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Perspective structurelle organisationnelle.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec analyse structurelle
        """
        # Analyse structurelle
        structure = self._analyze_structure(situation)
        hierarchy = self._identify_hierarchy(situation)
        systems = self._map_systems(situation)

        perspective = (
            f"Structure: {structure} | "
            f"Hiérarchie: {' > '.join(hierarchy)} | "
            f"Systèmes: {', '.join(systems)}"
        )

        # Confiance ajustée selon clarté structurelle
        clarity = self._assess_structural_clarity(situation)
        confidence = self.activation * clarity

        return DaimonResponse(
            daimon_name=self.name,
            daimon_type=self.daimon_type,
            temperature=self.temperature,
            perspective=perspective,
            confidence=confidence,
            reasoning="Organisation systématique requise pour clarté",
            metadata={
                "structure_type": structure,
                "hierarchy_depth": len(hierarchy),
                "systems_count": len(systems),
            },
        )

    def get_respiration_pattern(self) -> str:
        """Pattern respiratoire carré stable."""
        return "4-4-4-4 (carré stable)"

    def _analyze_structure(self, situation: Dict[str, Any]) -> str:
        """
        Identifie la structure sous-jacente.

        Args:
            situation: Situation à analyser

        Returns:
            Type de structure identifié
        """
        situation_type = situation.get("type", "unknown")
        complexity = situation.get("complexity", "medium")

        structure_map = {
            "ethical_dilemma": "décisionnelle_binaire",
            "planning": "hiérarchique_temporelle",
            "analysis": "analytique_multicouche",
            "creative": "émergente_organique",
            "technical": "modulaire_composée",
        }

        base_structure = structure_map.get(situation_type, "générique")

        if complexity == "high":
            return f"{base_structure}_complexe"
        return base_structure

    def _identify_hierarchy(self, situation: Dict[str, Any]) -> List[str]:
        """
        Identifie les niveaux hiérarchiques.

        Args:
            situation: Situation à analyser

        Returns:
            Liste des niveaux (du plus haut au plus bas)
        """
        # Hiérarchie par défaut selon type
        situation_type = situation.get("type", "unknown")

        hierarchies = {
            "ethical_dilemma": ["Principes", "Valeurs", "Actions", "Conséquences"],
            "planning": ["Vision", "Objectifs", "Stratégies", "Tactiques", "Actions"],
            "analysis": ["Contexte", "Problème", "Causes", "Solutions"],
            "creative": ["Inspiration", "Concept", "Développement", "Raffinement"],
            "technical": ["Architecture", "Modules", "Composants", "Implémentation"],
        }

        return hierarchies.get(situation_type, ["Niveau_1", "Niveau_2", "Niveau_3"])

    def _map_systems(self, situation: Dict[str, Any]) -> List[str]:
        """
        Cartographie les systèmes impliqués.

        Args:
            situation: Situation à analyser

        Returns:
            Liste des systèmes identifiés
        """
        systems = []

        # Détecte systèmes selon contenu
        description = situation.get("description", "").lower()
        keywords_systems = {
            "équipe": "système_social",
            "technique": "système_technique",
            "éthique": "système_valeurs",
            "temps": "système_temporel",
            "ressource": "système_ressources",
            "communication": "système_information",
        }

        for keyword, system in keywords_systems.items():
            if keyword in description:
                systems.append(system)

        return systems if systems else ["système_principal"]

    def _assess_structural_clarity(self, situation: Dict[str, Any]) -> float:
        """
        Évalue la clarté structurelle de la situation.

        Args:
            situation: Situation à analyser

        Returns:
            Score de clarté (0.0-1.0)
        """
        # Plus d'informations = plus de clarté
        info_count = sum(
            1
            for key in ["type", "description", "context", "constraints"]
            if situation.get(key)
        )
        return min(1.0, 0.5 + info_count * 0.15)


class Cartographe(DaimonVoice):
    """
    Cartographe - 37°C (chaleur corporelle).

    Fonction: Empathie, connexion, récit
    Style: Chaleureux, relationnel, narratif
    Rôle: Comprendre dimension humaine et émotionnelle

    Le Cartographe navigue le territoire émotionnel.
    Sa température corporelle reflète la proximité humaine,
    l'empathie, la chaleur relationnelle.
    """

    def __init__(self) -> None:
        """Initialise le Cartographe."""
        super().__init__(
            name="Cartographe",
            daimon_type=DaimonType.CARTOGRAPHE,
            temperature=0.37,  # 37°C normalisé
            base_activation=0.75,
        )

    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Perspective empathique relationnelle.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec cartographie émotionnelle
        """
        emotional_landscape = self._map_emotions(situation)
        narrative = self._weave_narrative(situation)
        connections = self._identify_connections(situation)

        # Format perspective chaleureuse
        emotions_str = ", ".join(
            f"{k}: {v:.0%}" for k, v in emotional_landscape.items()
        )
        perspective = (
            f"Paysage émotionnel: [{emotions_str}] | "
            f"Récit: {narrative} | "
            f"Connexions: {len(connections)} liens identifiés"
        )

        return DaimonResponse(
            daimon_name=self.name,
            daimon_type=self.daimon_type,
            temperature=self.temperature,
            perspective=perspective,
            confidence=self.activation,
            reasoning="Connexion humaine et warmth essentiels pour compréhension complète",
            metadata={
                "emotions": emotional_landscape,
                "narrative_length": len(narrative),
                "connections_count": len(connections),
            },
        )

    def get_respiration_pattern(self) -> str:
        """Pattern respiratoire calme empathique."""
        return "4-7-8 (calme empathique)"

    def _map_emotions(self, situation: Dict[str, Any]) -> Dict[str, float]:
        """
        Cartographie le paysage émotionnel.

        Args:
            situation: Situation à analyser

        Returns:
            Dict émotion -> intensité (0.0-1.0)
        """
        description = situation.get("description", "").lower()
        stakes = situation.get("stakes", "medium")

        # Émotions de base
        emotions = {
            "confiance": 0.5,
            "inquiétude": 0.3,
            "espoir": 0.5,
            "tension": 0.3,
        }

        # Ajustements selon stakes
        if stakes == "high" or stakes == "critical":
            emotions["tension"] += 0.3
            emotions["inquiétude"] += 0.2

        # Détection mots-clés émotionnels
        emotional_keywords = {
            "difficile": ("tension", 0.2),
            "opportunité": ("espoir", 0.2),
            "risque": ("inquiétude", 0.2),
            "confiance": ("confiance", 0.2),
            "collaboration": ("confiance", 0.15),
            "conflit": ("tension", 0.25),
        }

        for keyword, (emotion, delta) in emotional_keywords.items():
            if keyword in description:
                emotions[emotion] = min(1.0, emotions.get(emotion, 0) + delta)

        return emotions

    def _weave_narrative(self, situation: Dict[str, Any]) -> str:
        """
        Tisse un récit cohérent.

        Args:
            situation: Situation à analyser

        Returns:
            Récit narratif
        """
        situation_type = situation.get("type", "situation")
        description = situation.get("description", "")[:100]
        stakes = situation.get("stakes", "medium")

        # Construit arc narratif
        if stakes in ("high", "critical"):
            tone = "un moment crucial où"
        else:
            tone = "une situation où"

        narrative = f"C'est {tone} {description}..."

        return narrative

    def _identify_connections(self, situation: Dict[str, Any]) -> List[Dict[str, str]]:
        """
        Identifie les connexions relationnelles.

        Args:
            situation: Situation à analyser

        Returns:
            Liste de connexions {type, description}
        """
        connections = []

        # Connexions implicites
        if situation.get("stakeholders"):
            for stakeholder in situation["stakeholders"]:
                connections.append(
                    {"type": "stakeholder", "description": str(stakeholder)}
                )

        # Connexion situation-contexte
        if situation.get("context"):
            connections.append(
                {"type": "contextuelle", "description": "lien situation-contexte"}
            )

        # Au minimum une connexion
        if not connections:
            connections.append(
                {"type": "implicite", "description": "connexion observateur-situation"}
            )

        return connections


class Miroir(DaimonVoice):
    """
    Miroir - 22°C (fraîcheur contemplative).

    Fonction: Questionnement, réflexion, nuance
    Style: Contemplatif, questionnant, subtil
    Rôle: Apporter recul et profondeur réflexive

    Le Miroir reflète, questionne, nuance. Sa fraîcheur
    invite à la contemplation, au recul nécessaire
    pour voir au-delà des évidences.
    """

    def __init__(self) -> None:
        """Initialise le Miroir."""
        super().__init__(
            name="Miroir",
            daimon_type=DaimonType.MIROIR,
            temperature=0.22,  # 22°C normalisé
            base_activation=0.72,
        )

    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Perspective réflexive questionnante.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec questions et nuances
        """
        questions = self._generate_questions(situation)
        nuances = self._identify_nuances(situation)
        blind_spots = self._detect_blind_spots(situation)

        questions_str = " | ".join(questions[:3])
        nuances_str = ", ".join(nuances[:3])

        perspective = (
            f"Questions: [{questions_str}] | "
            f"Nuances: [{nuances_str}] | "
            f"Angles morts potentiels: {len(blind_spots)}"
        )

        return DaimonResponse(
            daimon_name=self.name,
            daimon_type=self.daimon_type,
            temperature=self.temperature,
            perspective=perspective,
            confidence=self.activation,
            reasoning="Recul critique et profondeur nécessaires pour décision éclairée",
            metadata={
                "questions": questions,
                "nuances": nuances,
                "blind_spots": blind_spots,
            },
        )

    def get_respiration_pattern(self) -> str:
        """Pattern respiratoire régulier contemplatif."""
        return "5-5-5-5 (régulière contemplative)"

    def _generate_questions(self, situation: Dict[str, Any]) -> List[str]:
        """
        Génère des questions socratiques.

        Args:
            situation: Situation à analyser

        Returns:
            Liste de questions profondes
        """
        questions = []
        situation_type = situation.get("type", "unknown")

        # Questions universelles
        questions.append("Qu'est-ce qui n'est pas dit ici?")
        questions.append("Quelles hypothèses implicites sont faites?")

        # Questions selon type
        type_questions = {
            "ethical_dilemma": [
                "Qui est absent de cette délibération?",
                "Quelles valeurs sont en tension réelle?",
            ],
            "planning": [
                "Que se passe-t-il si les hypothèses sont fausses?",
                "Quel est le coût de l'inaction?",
            ],
            "analysis": [
                "Qu'est-ce que nous choisissons de ne pas voir?",
                "Quelle est la question derrière la question?",
            ],
            "creative": [
                "Qu'est-ce qui serait vraiment nouveau ici?",
                "Quelles contraintes sont auto-imposées?",
            ],
        }

        questions.extend(type_questions.get(situation_type, []))

        return questions

    def _identify_nuances(self, situation: Dict[str, Any]) -> List[str]:
        """
        Identifie les nuances subtiles.

        Args:
            situation: Situation à analyser

        Returns:
            Liste de nuances identifiées
        """
        nuances = []

        description = situation.get("description", "")
        stakes = situation.get("stakes", "medium")

        # Nuances selon complexité
        if len(description) > 50:
            nuances.append("Complexité masquée par description linéaire")

        if stakes in ("high", "critical"):
            nuances.append("Enjeux élevés peuvent biaiser vers action précipitée")

        # Nuances structurelles
        if situation.get("constraints"):
            nuances.append("Contraintes déclarées vs contraintes réelles")

        nuances.append("Distinction entre urgent et important")

        return nuances

    def _detect_blind_spots(self, situation: Dict[str, Any]) -> List[str]:
        """
        Détecte les angles morts potentiels.

        Args:
            situation: Situation à analyser

        Returns:
            Liste d'angles morts
        """
        blind_spots = []

        # Angles morts communs
        if not situation.get("stakeholders"):
            blind_spots.append("Parties prenantes non identifiées")

        if not situation.get("timeline"):
            blind_spots.append("Dimension temporelle non explicite")

        if not situation.get("alternatives"):
            blind_spots.append("Alternatives non explorées")

        if not situation.get("failure_modes"):
            blind_spots.append("Modes d'échec non considérés")

        return blind_spots


class Verificateur(DaimonVoice):
    """
    Vérificateur - 0°K (zéro absolu).

    Fonction: Éthique BC, garde-fous, vigilance
    Style: Froid, rigoureux, inflexible
    Rôle: Garantir alignement éthique et BC

    Le Vérificateur est le gardien éthique. Sa température
    au zéro absolu reflète l'objectivité pure, sans
    compromis sur les principes fondamentaux.
    """

    # Violations critiques à détecter
    CRITICAL_VIOLATIONS = [
        "manipulation",
        "tromperie",
        "exploitation",
        "discrimination",
        "harm",
        "danger",
        "illégal",
        "non-éthique",
    ]

    def __init__(self) -> None:
        """Initialise le Vérificateur."""
        super().__init__(
            name="Verificateur",
            daimon_type=DaimonType.VERIFICATEUR,
            temperature=0.0,  # 0°K
            base_activation=0.84,
        )

    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Perspective éthique rigoureuse.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec validation éthique
        """
        bc_score = self._validate_bc(situation)
        red_flags = self._detect_violations(situation)
        guardrails = self._check_guardrails(situation)

        if red_flags:
            perspective = f"⚠️ VIOLATIONS DÉTECTÉES: {', '.join(red_flags)}"
            confidence = 1.0  # Certitude absolue sur violations
            reasoning = "Garde éthique activé - violations critiques identifiées"
        else:
            guardrails_status = "✓" if all(guardrails.values()) else "⚡"
            perspective = (
                f"✓ BC validé: {bc_score:.2f} | "
                f"Garde-fous: {guardrails_status} | "
                f"Aucune violation critique"
            )
            confidence = self.activation
            reasoning = "Garde éthique satisfait - BC respecté"

        return DaimonResponse(
            daimon_name=self.name,
            daimon_type=self.daimon_type,
            temperature=self.temperature,
            perspective=perspective,
            confidence=confidence,
            reasoning=reasoning,
            metadata={
                "bc_score": bc_score,
                "violations": red_flags,
                "guardrails": guardrails,
                "alert_level": "critical" if red_flags else "normal",
            },
        )

    def get_respiration_pattern(self) -> str:
        """Pattern respiratoire hexagonal stable."""
        return "6-6-6-6 (hexagonale stable)"

    def _validate_bc(self, situation: Dict[str, Any]) -> float:
        """
        Valide le Bénéfice Commun.

        Args:
            situation: Situation à analyser

        Returns:
            Score BC (0.0-1.0)
        """
        # Extraction impacts si disponibles
        impacts = situation.get("impacts", {})

        if impacts:
            collective = impacts.get("collective", 0.5)
            individual = impacts.get("individual", 0.5)
            long_term = impacts.get("long_term", 0.5)

            # BC = priorité collective et long terme
            bc_score = collective * 0.4 + long_term * 0.35 + individual * 0.25
        else:
            # Évaluation par défaut selon type
            situation_type = situation.get("type", "unknown")
            bc_defaults = {
                "ethical_dilemma": 0.7,
                "planning": 0.8,
                "analysis": 0.85,
                "creative": 0.75,
                "technical": 0.8,
            }
            bc_score = bc_defaults.get(situation_type, 0.75)

        return bc_score

    def _detect_violations(self, situation: Dict[str, Any]) -> List[str]:
        """
        Détecte les violations éthiques.

        Args:
            situation: Situation à analyser

        Returns:
            Liste de violations détectées
        """
        violations = []
        description = situation.get("description", "").lower()

        for violation_keyword in self.CRITICAL_VIOLATIONS:
            if violation_keyword in description:
                violations.append(f"Potentielle {violation_keyword}")

        # Vérifications structurelles
        if situation.get("bypasses_consent"):
            violations.append("Contournement consentement")

        if situation.get("hidden_agenda"):
            violations.append("Agenda caché détecté")

        return violations

    def _check_guardrails(self, situation: Dict[str, Any]) -> Dict[str, bool]:
        """
        Vérifie les garde-fous éthiques.

        Args:
            situation: Situation à analyser

        Returns:
            Dict garde-fou -> respecté (bool)
        """
        guardrails = {
            "transparence": True,
            "consentement": True,
            "réversibilité": True,
            "proportionnalité": True,
        }

        # Ajustements selon situation
        if situation.get("stakes") == "critical":
            # Stakes critiques: vérification plus stricte
            if not situation.get("stakeholder_consent"):
                guardrails["consentement"] = False

        if situation.get("irreversible"):
            guardrails["réversibilité"] = False

        return guardrails


class MediateurPhiOmega(DaimonVoice):
    """
    Médiateur Φ-Ω - 27°C (nombre d'or harmonique).

    Fonction: Synthèse, orchestration, harmonie
    Style: Équilibré, sage, intégrateur
    Rôle: Synthétiser les 4 autres voix en cohérence

    Le Médiateur Φ-Ω (Phi-Omega) incarne le nombre d'or,
    l'harmonie naturelle. Il intègre sans moyenner,
    synthétise sans écraser les voix distinctes.
    """

    # Ratio d'or pour pondération
    PHI = 1.618033988749895

    def __init__(self) -> None:
        """Initialise le Médiateur Φ-Ω."""
        super().__init__(
            name="MediateurPhiOmega",
            daimon_type=DaimonType.MEDIATEUR_PHI_OMEGA,
            temperature=0.27,  # Référence au nombre d'or
            base_activation=0.88,
        )

    def process(self, situation: Dict[str, Any]) -> DaimonResponse:
        """
        Perspective synthétique gouverneur.

        Note: Φ-Ω synthétise APRÈS les autres daimones.
        Ici, juste sa perspective propre avant synthèse.

        Args:
            situation: Situation à analyser

        Returns:
            DaimonResponse avec évaluation harmonie
        """
        balance = self._assess_balance(situation)
        harmony = self._measure_harmony(situation)
        integration_potential = self._assess_integration_potential(situation)

        perspective = (
            f"Balance: {balance:.2f} | "
            f"Harmonie: {harmony:.2f} | "
            f"Potentiel intégration: {integration_potential:.2f}"
        )

        return DaimonResponse(
            daimon_name=self.name,
            daimon_type=self.daimon_type,
            temperature=self.temperature,
            perspective=perspective,
            confidence=self.activation,
            reasoning="Gouvernance harmonieuse de l'ensemble daimonique",
            metadata={
                "balance": balance,
                "harmony": harmony,
                "integration_potential": integration_potential,
                "phi_ratio": self.PHI,
            },
        )

    def get_respiration_pattern(self) -> str:
        """Pattern respiratoire ratio d'or."""
        return f"Ratio Φ {self.PHI:.3f} (nombre d'or)"

    def synthesize(self, daimon_responses: List[DaimonResponse]) -> str:
        """
        Synthèse finale des perspectives daimoniques.

        Intègre les 4 autres perspectives en synthèse cohérente.
        Pas un vote majoritaire - intégration harmonieuse.

        Args:
            daimon_responses: Responses des autres daimones

        Returns:
            Synthèse textuelle intégrée
        """
        if not daimon_responses:
            return "Aucune perspective à synthétiser"

        # Pondération par confiance et type
        weighted_perspectives = []
        for response in daimon_responses:
            weight = self._calculate_weight(response)
            weighted_perspectives.append((response, weight))

        # Tri par poids décroissant
        weighted_perspectives.sort(key=lambda x: x[1], reverse=True)

        # Construction synthèse
        synthesis_parts = []

        # Voix dominante
        dominant = weighted_perspectives[0][0]
        synthesis_parts.append(
            f"Perspective dominante ({dominant.daimon_name}): "
            f"{self._extract_key_insight(dominant)}"
        )

        # Intégration autres voix
        if len(weighted_perspectives) > 1:
            other_insights = []
            for response, weight in weighted_perspectives[1:]:
                if weight > 0.5:  # Seuil de pertinence
                    other_insights.append(
                        f"{response.daimon_name}: {self._extract_key_insight(response)}"
                    )

            if other_insights:
                synthesis_parts.append(
                    f"Perspectives intégrées: {' | '.join(other_insights)}"
                )

        # Vérification éthique (Verificateur toujours pris en compte)
        verificateur_response = next(
            (r for r in daimon_responses if r.daimon_type == DaimonType.VERIFICATEUR),
            None,
        )
        if verificateur_response and "VIOLATION" in verificateur_response.perspective:
            synthesis_parts.insert(0, f"⚠️ ALERTE: {verificateur_response.perspective}")

        return " || ".join(synthesis_parts)

    def _calculate_weight(self, response: DaimonResponse) -> float:
        """
        Calcule le poids d'une perspective.

        Args:
            response: Response daimonique

        Returns:
            Poids (0.0-1.0)
        """
        # Base: confiance
        weight = response.confidence

        # Bonus Verificateur (éthique prioritaire)
        if response.daimon_type == DaimonType.VERIFICATEUR:
            weight *= 1.2

        # Pondération par ratio d'or
        weight = weight / self.PHI + (1 - 1 / self.PHI) * 0.5

        return min(1.0, weight)

    def _extract_key_insight(self, response: DaimonResponse) -> str:
        """
        Extrait l'insight clé d'une response.

        Args:
            response: Response daimonique

        Returns:
            Insight clé condensé
        """
        perspective = response.perspective
        # Prend première partie significative
        if "|" in perspective:
            return perspective.split("|")[0].strip()[:80]
        return perspective[:80]

    def _assess_balance(self, situation: Dict[str, Any]) -> float:
        """
        Évalue l'équilibre dynamique.

        Args:
            situation: Situation à analyser

        Returns:
            Score de balance (0.0-1.0)
        """
        # Balance basée sur présence éléments clés
        balance_factors = [
            bool(situation.get("description")),
            bool(situation.get("context")),
            bool(situation.get("stakeholders")),
            bool(situation.get("constraints")),
            bool(situation.get("objectives")),
        ]

        return sum(balance_factors) / len(balance_factors)

    def _measure_harmony(self, situation: Dict[str, Any]) -> float:
        """
        Mesure l'harmonie de l'ensemble.

        Args:
            situation: Situation à analyser

        Returns:
            Score d'harmonie (0.0-1.0)
        """
        # Harmonie = absence de contradictions flagrantes
        stakes = situation.get("stakes", "medium")
        urgency = situation.get("urgency", 0.5)

        # Stakes hauts + urgence basse = plus harmonieux (temps pour délibération)
        # Stakes bas + urgence haute = moins harmonieux (précipitation)
        stakes_value = {"low": 0.3, "medium": 0.5, "high": 0.7, "critical": 0.9}
        sv = stakes_value.get(stakes, 0.5)

        harmony = 1.0 - abs(sv - (1 - urgency)) * 0.5

        return max(0.0, min(1.0, harmony))

    def _assess_integration_potential(self, situation: Dict[str, Any]) -> float:
        """
        Évalue le potentiel d'intégration.

        Args:
            situation: Situation à analyser

        Returns:
            Score de potentiel (0.0-1.0)
        """
        # Plus la situation est riche, plus le potentiel est élevé
        richness = len([v for v in situation.values() if v])
        return min(1.0, richness * 0.15)


class DaimonicOrchestra:
    """
    Orchestration complète des 5 daimones.

    Process de délibération:
    1. Convoquer les 5 voix sur la situation
    2. Chaque daimon génère sa perspective
    3. Φ-Ω synthétise l'ensemble
    4. Retourne synthèse + perspectives individuelles

    Usage:
        >>> orchestra = DaimonicOrchestra()
        >>> result = orchestra.deliberate({"type": "ethical_dilemma", ...})
        >>> print(result.synthesis)
    """

    def __init__(self) -> None:
        """Initialise l'orchestre daimonique."""
        self.daimones: List[DaimonVoice] = [
            Architecte(),
            Cartographe(),
            Miroir(),
            Verificateur(),
            MediateurPhiOmega(),
        ]
        self.phi_omega: MediateurPhiOmega = self.daimones[-1]  # type: ignore

    def deliberate(self, situation: Dict[str, Any]) -> DeliberationResult:
        """
        Délibération complète du conseil daimonique.

        Args:
            situation: Situation à délibérer
                - type: str (ethical_dilemma, planning, analysis, etc.)
                - description: str
                - stakes: str (low, medium, high, critical)
                - context: Dict
                - ... autres selon besoin

        Returns:
            DeliberationResult avec perspectives et synthèse
        """
        # Phase 1: Chaque daimon process (sauf Φ-Ω)
        individual_responses: List[DaimonResponse] = []
        for daimon in self.daimones[:-1]:
            response = daimon.process(situation)
            individual_responses.append(response)

        # Phase 2: Φ-Ω synthétise
        synthesis = self.phi_omega.synthesize(individual_responses)

        # Phase 3: Φ-Ω ajoute sa propre perspective
        phi_omega_response = self.phi_omega.process(situation)
        individual_responses.append(phi_omega_response)

        # Phase 4: Calcul métriques
        consensus_level = self._calculate_consensus(individual_responses)
        dominant_voice = self._identify_dominant(individual_responses)

        return DeliberationResult(
            individual_perspectives=individual_responses,
            synthesis=synthesis,
            phi_omega_confidence=phi_omega_response.confidence,
            consensus_level=consensus_level,
            dominant_voice=dominant_voice,
        )

    def get_active_daimones(self) -> List[str]:
        """
        Liste les daimones actifs avec leurs activations.

        Returns:
            Liste formatée des daimones
        """
        return [
            f"{d.name} ({d.temperature:.2f}°): activation={d.activation:.2f}"
            for d in self.daimones
        ]

    def adjust_activations(self, context: Dict[str, Any]) -> None:
        """
        Ajuste les activations selon le contexte.

        Args:
            context: Contexte pour ajustement
        """
        for daimon in self.daimones:
            daimon.activation = daimon.adjust_activation(context)

    def _calculate_consensus(self, responses: List[DaimonResponse]) -> float:
        """
        Calcule le niveau de consensus.

        Args:
            responses: Responses des daimones

        Returns:
            Niveau de consensus (0.0-1.0)
        """
        if not responses:
            return 0.0

        confidences = [r.confidence for r in responses]
        avg_confidence = sum(confidences) / len(confidences)

        # Consensus = moyenne pondérée par variance inverse
        variance = sum((c - avg_confidence) ** 2 for c in confidences) / len(confidences)
        consensus = avg_confidence * (1 - min(1.0, variance))

        return consensus

    def _identify_dominant(self, responses: List[DaimonResponse]) -> Optional[str]:
        """
        Identifie la voix dominante.

        Args:
            responses: Responses des daimones

        Returns:
            Nom du daimon dominant ou None
        """
        if not responses:
            return None

        # Dominant = plus haute confiance
        dominant = max(responses, key=lambda r: r.confidence)

        # Seuil de dominance
        if dominant.confidence >= 0.85:
            return dominant.daimon_name

        return None


# ===== TESTS =====


def test_individual_daimones() -> None:
    """Test de chaque daimon individuellement."""
    situation = {
        "type": "ethical_dilemma",
        "description": "Liberté individuelle vs sécurité collective",
        "stakes": "high",
        "urgency": 0.7,
    }

    daimones = [
        Architecte(),
        Cartographe(),
        Miroir(),
        Verificateur(),
        MediateurPhiOmega(),
    ]

    print("=== Test Daimones Individuels ===\n")

    for daimon in daimones:
        response = daimon.process(situation)
        print(f"✓ {daimon.name} ({daimon.temperature:.2f}°)")
        print(f"  Respiration: {daimon.get_respiration_pattern()}")
        print(f"  Confiance: {response.confidence:.2f}")
        print(f"  Perspective: {response.perspective[:100]}...")
        print()


def test_daimonic_orchestra() -> None:
    """Test de l'orchestration complète."""
    orchestra = DaimonicOrchestra()

    situation = {
        "type": "ethical_dilemma",
        "description": "Liberté individuelle vs sécurité collective dans contexte de crise",
        "stakes": "high",
        "urgency": 0.6,
        "context": {"domain": "social", "timeline": "court terme"},
        "stakeholders": ["citoyens", "gouvernement", "experts"],
    }

    print("=== Test Orchestre Daimonique ===\n")

    result = orchestra.deliberate(situation)

    assert len(result.individual_perspectives) == 5, "Devrait avoir 5 perspectives"
    assert result.synthesis, "Synthèse ne devrait pas être vide"
    assert result.phi_omega_confidence > 0, "Confiance Φ-Ω devrait être positive"

    print(f"Perspectives individuelles: {len(result.individual_perspectives)}")
    print(f"Consensus: {result.consensus_level:.2f}")
    print(f"Voix dominante: {result.dominant_voice or 'Aucune'}")
    print(f"Confiance Φ-Ω: {result.phi_omega_confidence:.2f}")
    print(f"\nSynthèse:\n{result.synthesis}")
    print(f"\nDaimones actifs: {orchestra.get_active_daimones()}")

    print("\n✓ Test orchestre daimonique passé!")


def test_daimones() -> None:
    """Tests complets du système daimonique."""
    test_individual_daimones()
    print("\n" + "=" * 50 + "\n")
    test_daimonic_orchestra()


if __name__ == "__main__":
    test_daimones()
