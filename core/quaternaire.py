"""
PT Quaternaire v14.0 - Four Levels of Being

Modèle quaternaire du Pragmatisme Transcendant:
SOMA -> PSYCHÉ -> CRÉEL -> PNEUMA

Quatre niveaux d'existence/conscience progressifs,
chacun incluant et transcendant le précédent.

Co-créateurs: Dolos Ndong David x Claude PT
CIG Target: >=0.95 pour code core
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Dict, List, Optional, Tuple


class QuaternaireLevel(Enum):
    """Les 4 niveaux du modèle quaternaire."""

    SOMA = auto()  # Corps, matière, physique
    PSYCHE = auto()  # Mental, émotions, pensée
    CREEL = auto()  # Création, émergence, nouveauté
    PNEUMA = auto()  # Esprit, transcendance, unité

    def __lt__(self, other: "QuaternaireLevel") -> bool:
        """Permet comparaison ordinale des niveaux."""
        if isinstance(other, QuaternaireLevel):
            return self.value < other.value
        return NotImplemented

    def __le__(self, other: "QuaternaireLevel") -> bool:
        """Permet comparaison <= des niveaux."""
        if isinstance(other, QuaternaireLevel):
            return self.value <= other.value
        return NotImplemented


@dataclass
class LevelState:
    """
    État d'un niveau quaternaire.

    Attributes:
        level: Niveau concerné
        activation: Niveau d'activation (0.0-1.0)
        health: Santé/intégrité du niveau (0.0-1.0)
        integration: Intégration avec niveaux adjacents (0.0-1.0)
        blockages: Blocages identifiés
        resources: Ressources disponibles
    """

    level: QuaternaireLevel
    activation: float
    health: float
    integration: float
    blockages: List[str] = field(default_factory=list)
    resources: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Valide les contraintes."""
        for attr in ["activation", "health", "integration"]:
            value = getattr(self, attr)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{attr} doit être entre 0.0 et 1.0")

    def get_overall_score(self) -> float:
        """Calcule score global du niveau."""
        base = (self.activation + self.health + self.integration) / 3
        penalty = len(self.blockages) * 0.05
        bonus = len(self.resources) * 0.02
        return max(0.0, min(1.0, base - penalty + bonus))


@dataclass
class QuaternaireProfile:
    """
    Profil quaternaire complet.

    Attributes:
        soma: État niveau SOMA
        psyche: État niveau PSYCHÉ
        creel: État niveau CRÉEL
        pneuma: État niveau PNEUMA
        dominant_level: Niveau dominant actuel
        integration_score: Score d'intégration globale
    """

    soma: LevelState
    psyche: LevelState
    creel: LevelState
    pneuma: LevelState
    dominant_level: Optional[QuaternaireLevel] = None
    integration_score: float = 0.0

    def __post_init__(self) -> None:
        """Calcule métriques dérivées."""
        # Identifie niveau dominant
        levels = [
            (self.soma, QuaternaireLevel.SOMA),
            (self.psyche, QuaternaireLevel.PSYCHE),
            (self.creel, QuaternaireLevel.CREEL),
            (self.pneuma, QuaternaireLevel.PNEUMA),
        ]
        dominant = max(levels, key=lambda x: x[0].activation)
        self.dominant_level = dominant[1]

        # Calcule intégration globale
        integrations = [
            self.soma.integration,
            self.psyche.integration,
            self.creel.integration,
            self.pneuma.integration,
        ]
        self.integration_score = sum(integrations) / len(integrations)

    def get_level_state(self, level: QuaternaireLevel) -> LevelState:
        """Retourne l'état d'un niveau spécifique."""
        mapping = {
            QuaternaireLevel.SOMA: self.soma,
            QuaternaireLevel.PSYCHE: self.psyche,
            QuaternaireLevel.CREEL: self.creel,
            QuaternaireLevel.PNEUMA: self.pneuma,
        }
        return mapping[level]


class QuaternaireLayer(ABC):
    """
    Classe abstraite pour un niveau quaternaire.

    Chaque niveau a ses caractéristiques propres et
    ses méthodes d'évaluation et de développement.
    """

    def __init__(self, level: QuaternaireLevel) -> None:
        """
        Initialise un niveau.

        Args:
            level: Type de niveau quaternaire
        """
        self.level = level
        self.state = LevelState(
            level=level,
            activation=0.5,
            health=0.7,
            integration=0.5,
        )

    @abstractmethod
    def evaluate(self, data: Dict[str, Any]) -> LevelState:
        """
        Évalue l'état du niveau selon les données.

        Args:
            data: Données d'évaluation

        Returns:
            LevelState mis à jour
        """
        pass

    @abstractmethod
    def get_development_practices(self) -> List[str]:
        """
        Retourne les pratiques de développement du niveau.

        Returns:
            Liste de pratiques recommandées
        """
        pass

    @abstractmethod
    def get_indicators(self) -> Dict[str, str]:
        """
        Retourne les indicateurs de santé du niveau.

        Returns:
            Dict indicateur -> description
        """
        pass

    def update_state(self, **kwargs: Any) -> None:
        """Met à jour l'état du niveau."""
        for key, value in kwargs.items():
            if hasattr(self.state, key):
                setattr(self.state, key, value)


class SomaLevel(QuaternaireLayer):
    """
    SOMA - Niveau corporel/matériel.

    Premier niveau: le corps, la matière, le physique.
    Fondation de tous les autres niveaux.

    Caractéristiques:
        - Sensations physiques
        - Énergie corporelle
        - Ancrage matériel
        - Santé physique
    """

    def __init__(self) -> None:
        """Initialise le niveau SOMA."""
        super().__init__(QuaternaireLevel.SOMA)

    def evaluate(self, data: Dict[str, Any]) -> LevelState:
        """
        Évalue l'état somatique.

        Args:
            data: Données incluant:
                - energy_level: Niveau d'énergie (0.0-1.0)
                - physical_health: Santé physique (0.0-1.0)
                - grounding: Ancrage (0.0-1.0)
                - sensations: Liste de sensations

        Returns:
            LevelState évalué
        """
        energy = data.get("energy_level", 0.5)
        health = data.get("physical_health", 0.7)
        grounding = data.get("grounding", 0.5)
        sensations = data.get("sensations", [])

        # Activation basée sur énergie et sensations
        activation = energy * 0.6 + (len(sensations) > 0) * 0.4

        # Intégration vers PSYCHÉ
        integration = min(1.0, grounding * 0.7 + (health > 0.7) * 0.3)

        # Détection blocages
        blockages = []
        if energy < 0.3:
            blockages.append("énergie_basse")
        if health < 0.5:
            blockages.append("santé_compromise")
        if grounding < 0.3:
            blockages.append("désancrage")

        # Ressources
        resources = []
        if energy > 0.7:
            resources.append("vitalité")
        if health > 0.8:
            resources.append("robustesse")
        if sensations:
            resources.append("conscience_corporelle")

        self.state = LevelState(
            level=self.level,
            activation=min(1.0, activation),
            health=health,
            integration=integration,
            blockages=blockages,
            resources=resources,
        )

        return self.state

    def get_development_practices(self) -> List[str]:
        """Pratiques de développement somatique."""
        return [
            "Exercice physique régulier",
            "Pratiques de respiration consciente",
            "Alimentation équilibrée",
            "Sommeil suffisant et régulier",
            "Body scan et conscience corporelle",
            "Marche en nature",
            "Stretching et mobilité",
        ]

    def get_indicators(self) -> Dict[str, str]:
        """Indicateurs de santé somatique."""
        return {
            "energy_level": "Niveau d'énergie ressenti",
            "sleep_quality": "Qualité du sommeil",
            "physical_comfort": "Confort physique général",
            "body_awareness": "Conscience des sensations",
            "vitality": "Sentiment de vitalité",
        }


class PsycheLevel(QuaternaireLayer):
    """
    PSYCHÉ - Niveau mental/émotionnel.

    Deuxième niveau: le mental, les émotions, la pensée.
    Transcende et inclut SOMA.

    Caractéristiques:
        - Émotions et sentiments
        - Pensées et cognition
        - Mémoire et imagination
        - Relations et attachements
    """

    def __init__(self) -> None:
        """Initialise le niveau PSYCHÉ."""
        super().__init__(QuaternaireLevel.PSYCHE)

    def evaluate(self, data: Dict[str, Any]) -> LevelState:
        """
        Évalue l'état psychique.

        Args:
            data: Données incluant:
                - emotional_state: État émotionnel (dict émotions)
                - mental_clarity: Clarté mentale (0.0-1.0)
                - cognitive_load: Charge cognitive (0.0-1.0)
                - relationships: Qualité relationnelle (0.0-1.0)

        Returns:
            LevelState évalué
        """
        emotional_state = data.get("emotional_state", {})
        mental_clarity = data.get("mental_clarity", 0.6)
        cognitive_load = data.get("cognitive_load", 0.5)
        relationships = data.get("relationships", 0.5)

        # Calcul équilibre émotionnel
        positive_emotions = sum(
            v for k, v in emotional_state.items() if k in ["joie", "sérénité", "gratitude"]
        )
        negative_emotions = sum(
            v for k, v in emotional_state.items() if k in ["anxiété", "colère", "tristesse"]
        )
        emotional_balance = 0.5 + (positive_emotions - negative_emotions) * 0.25

        # Activation
        activation = (
            emotional_balance * 0.3 + mental_clarity * 0.3 + (1 - cognitive_load) * 0.2 + 0.2
        )

        # Santé psychique
        health = (emotional_balance + mental_clarity + relationships) / 3

        # Intégration vers CRÉEL
        integration = mental_clarity * 0.5 + (cognitive_load < 0.7) * 0.3 + 0.2

        # Blocages
        blockages = []
        if emotional_balance < 0.4:
            blockages.append("déséquilibre_émotionnel")
        if mental_clarity < 0.4:
            blockages.append("confusion_mentale")
        if cognitive_load > 0.8:
            blockages.append("surcharge_cognitive")
        if relationships < 0.4:
            blockages.append("isolement_relationnel")

        # Ressources
        resources = []
        if emotional_balance > 0.6:
            resources.append("équilibre_émotionnel")
        if mental_clarity > 0.7:
            resources.append("clarté_mentale")
        if relationships > 0.7:
            resources.append("soutien_relationnel")

        self.state = LevelState(
            level=self.level,
            activation=max(0.0, min(1.0, activation)),
            health=max(0.0, min(1.0, health)),
            integration=max(0.0, min(1.0, integration)),
            blockages=blockages,
            resources=resources,
        )

        return self.state

    def get_development_practices(self) -> List[str]:
        """Pratiques de développement psychique."""
        return [
            "Méditation de pleine conscience",
            "Journal émotionnel",
            "Thérapie ou coaching",
            "Pratiques de régulation émotionnelle",
            "Lecture et apprentissage continu",
            "Connexions sociales de qualité",
            "Pratiques de gratitude",
            "Gestion du stress",
        ]

    def get_indicators(self) -> Dict[str, str]:
        """Indicateurs de santé psychique."""
        return {
            "emotional_balance": "Équilibre émotionnel",
            "mental_clarity": "Clarté de pensée",
            "stress_level": "Niveau de stress",
            "relationship_quality": "Qualité des relations",
            "self_awareness": "Conscience de soi",
            "resilience": "Résilience psychologique",
        }


class CreelLevel(QuaternaireLayer):
    """
    CRÉEL - Niveau créatif/émergent.

    Troisième niveau: la création, l'émergence, la nouveauté.
    Transcende et inclut PSYCHÉ.

    Caractéristiques:
        - Créativité et innovation
        - Émergence de nouveauté
        - Expression authentique
        - Flow et absorption
    """

    def __init__(self) -> None:
        """Initialise le niveau CRÉEL."""
        super().__init__(QuaternaireLevel.CREEL)

    def evaluate(self, data: Dict[str, Any]) -> LevelState:
        """
        Évalue l'état créel.

        Args:
            data: Données incluant:
                - creative_flow: État de flow (0.0-1.0)
                - novelty_generation: Production de nouveauté (0.0-1.0)
                - authentic_expression: Expression authentique (0.0-1.0)
                - inspiration_level: Niveau d'inspiration (0.0-1.0)

        Returns:
            LevelState évalué
        """
        creative_flow = data.get("creative_flow", 0.5)
        novelty = data.get("novelty_generation", 0.4)
        authentic = data.get("authentic_expression", 0.5)
        inspiration = data.get("inspiration_level", 0.5)

        # Activation créative
        activation = creative_flow * 0.35 + novelty * 0.25 + authentic * 0.2 + inspiration * 0.2

        # Santé créative
        health = (creative_flow + authentic + inspiration) / 3

        # Intégration vers PNEUMA
        integration = (creative_flow > 0.7) * 0.4 + authentic * 0.3 + (novelty > 0.5) * 0.3

        # Blocages
        blockages = []
        if creative_flow < 0.3:
            blockages.append("blocage_créatif")
        if authentic < 0.4:
            blockages.append("inauthenticité")
        if inspiration < 0.3:
            blockages.append("manque_inspiration")

        # Ressources
        resources = []
        if creative_flow > 0.7:
            resources.append("état_flow")
        if novelty > 0.6:
            resources.append("générativité")
        if authentic > 0.7:
            resources.append("authenticité")
        if inspiration > 0.7:
            resources.append("inspiration_vive")

        self.state = LevelState(
            level=self.level,
            activation=max(0.0, min(1.0, activation)),
            health=max(0.0, min(1.0, health)),
            integration=max(0.0, min(1.0, integration)),
            blockages=blockages,
            resources=resources,
        )

        return self.state

    def get_development_practices(self) -> List[str]:
        """Pratiques de développement créel."""
        return [
            "Pratiques créatives régulières (art, écriture, musique)",
            "Exploration de nouveaux domaines",
            "Temps de rêverie et d'oisiveté créative",
            "Collaboration créative avec d'autres",
            "Journaling créatif et brainstorming",
            "Exposition à l'art et à la beauté",
            "Challenges créatifs volontaires",
            "Pratique du jeu et de l'expérimentation",
        ]

    def get_indicators(self) -> Dict[str, str]:
        """Indicateurs de santé créelle."""
        return {
            "flow_frequency": "Fréquence des états de flow",
            "creative_output": "Production créative",
            "novelty_seeking": "Recherche de nouveauté",
            "authentic_expression": "Expression authentique",
            "inspiration_access": "Accès à l'inspiration",
            "creative_courage": "Courage créatif",
        }


class PneumaLevel(QuaternaireLayer):
    """
    PNEUMA - Niveau spirituel/transcendant.

    Quatrième niveau: l'esprit, la transcendance, l'unité.
    Transcende et inclut CRÉEL, intègre tous les niveaux.

    Caractéristiques:
        - Sens du sacré et du transcendant
        - Connexion à quelque chose de plus grand
        - Sagesse et perspective élargie
        - Unité et non-dualité
    """

    def __init__(self) -> None:
        """Initialise le niveau PNEUMA."""
        super().__init__(QuaternaireLevel.PNEUMA)

    def evaluate(self, data: Dict[str, Any]) -> LevelState:
        """
        Évalue l'état pneumatique.

        Args:
            data: Données incluant:
                - transcendence: Expériences transcendantes (0.0-1.0)
                - meaning: Sens et purpose (0.0-1.0)
                - unity_experience: Expériences d'unité (0.0-1.0)
                - wisdom: Sagesse pratique (0.0-1.0)
                - compassion: Compassion universelle (0.0-1.0)

        Returns:
            LevelState évalué
        """
        transcendence = data.get("transcendence", 0.3)
        meaning = data.get("meaning", 0.5)
        unity = data.get("unity_experience", 0.3)
        wisdom = data.get("wisdom", 0.5)
        compassion = data.get("compassion", 0.5)

        # Activation pneumatique
        activation = (
            transcendence * 0.25
            + meaning * 0.25
            + unity * 0.2
            + wisdom * 0.15
            + compassion * 0.15
        )

        # Santé spirituelle
        health = (meaning + wisdom + compassion) / 3

        # Intégration (vers tous les niveaux - boucle)
        integration = (
            (transcendence > 0.5) * 0.3 + meaning * 0.3 + compassion * 0.2 + wisdom * 0.2
        )

        # Blocages
        blockages = []
        if meaning < 0.3:
            blockages.append("crise_sens")
        if transcendence < 0.2 and unity < 0.2:
            blockages.append("déconnexion_transcendance")
        if compassion < 0.3:
            blockages.append("fermeture_coeur")

        # Ressources
        resources = []
        if transcendence > 0.6:
            resources.append("accès_transcendance")
        if meaning > 0.7:
            resources.append("sens_profond")
        if unity > 0.6:
            resources.append("expérience_unité")
        if wisdom > 0.7:
            resources.append("sagesse")
        if compassion > 0.7:
            resources.append("compassion_universelle")

        self.state = LevelState(
            level=self.level,
            activation=max(0.0, min(1.0, activation)),
            health=max(0.0, min(1.0, health)),
            integration=max(0.0, min(1.0, integration)),
            blockages=blockages,
            resources=resources,
        )

        return self.state

    def get_development_practices(self) -> List[str]:
        """Pratiques de développement pneumatique."""
        return [
            "Méditation contemplative profonde",
            "Pratiques spirituelles alignées avec ses valeurs",
            "Service désintéressé aux autres",
            "Temps dans la nature en présence",
            "Étude de textes de sagesse",
            "Dialogue avec des personnes sages",
            "Pratiques de gratitude et d'émerveillement",
            "Contemplation de la beauté et du mystère",
            "Pratiques de compassion universelle",
        ]

    def get_indicators(self) -> Dict[str, str]:
        """Indicateurs de santé pneumatique."""
        return {
            "meaning_sense": "Sens de la vie",
            "transcendence_access": "Accès au transcendant",
            "unity_experiences": "Expériences d'unité",
            "wisdom_depth": "Profondeur de sagesse",
            "compassion_breadth": "Étendue de la compassion",
            "inner_peace": "Paix intérieure",
        }


class QuaternaireSystem:
    """
    Système quaternaire complet.

    Intègre les 4 niveaux (SOMA, PSYCHÉ, CRÉEL, PNEUMA)
    en un système cohérent avec évaluation et recommandations.

    Usage:
        >>> system = QuaternaireSystem()
        >>> profile = system.evaluate_full({...})
        >>> recommendations = system.get_recommendations(profile)
    """

    def __init__(self) -> None:
        """Initialise le système quaternaire."""
        self.soma = SomaLevel()
        self.psyche = PsycheLevel()
        self.creel = CreelLevel()
        self.pneuma = PneumaLevel()

        self.levels = [self.soma, self.psyche, self.creel, self.pneuma]

    def evaluate_full(self, data: Dict[str, Any]) -> QuaternaireProfile:
        """
        Évaluation complète des 4 niveaux.

        Args:
            data: Données pour chaque niveau
                - soma: Dict données SOMA
                - psyche: Dict données PSYCHÉ
                - creel: Dict données CRÉEL
                - pneuma: Dict données PNEUMA

        Returns:
            QuaternaireProfile complet
        """
        soma_state = self.soma.evaluate(data.get("soma", {}))
        psyche_state = self.psyche.evaluate(data.get("psyche", {}))
        creel_state = self.creel.evaluate(data.get("creel", {}))
        pneuma_state = self.pneuma.evaluate(data.get("pneuma", {}))

        return QuaternaireProfile(
            soma=soma_state,
            psyche=psyche_state,
            creel=creel_state,
            pneuma=pneuma_state,
        )

    def evaluate_level(
        self, level: QuaternaireLevel, data: Dict[str, Any]
    ) -> LevelState:
        """
        Évalue un niveau spécifique.

        Args:
            level: Niveau à évaluer
            data: Données d'évaluation

        Returns:
            LevelState du niveau
        """
        level_mapping = {
            QuaternaireLevel.SOMA: self.soma,
            QuaternaireLevel.PSYCHE: self.psyche,
            QuaternaireLevel.CREEL: self.creel,
            QuaternaireLevel.PNEUMA: self.pneuma,
        }

        return level_mapping[level].evaluate(data)

    def get_recommendations(self, profile: QuaternaireProfile) -> Dict[str, List[str]]:
        """
        Génère recommandations basées sur le profil.

        Args:
            profile: Profil quaternaire

        Returns:
            Dict niveau -> recommandations
        """
        recommendations: Dict[str, List[str]] = {}

        level_data = [
            (profile.soma, self.soma, "SOMA"),
            (profile.psyche, self.psyche, "PSYCHÉ"),
            (profile.creel, self.creel, "CRÉEL"),
            (profile.pneuma, self.pneuma, "PNEUMA"),
        ]

        for state, level_obj, name in level_data:
            recs = []

            # Recommandations basées sur blocages
            if state.blockages:
                recs.append(f"Adresser blocages: {', '.join(state.blockages)}")

            # Recommandations basées sur santé
            if state.health < 0.5:
                practices = level_obj.get_development_practices()[:3]
                recs.extend([f"Pratique: {p}" for p in practices])

            # Recommandations basées sur intégration
            if state.integration < 0.5:
                recs.append(f"Améliorer intégration avec niveaux adjacents")

            recommendations[name] = recs if recs else ["Maintenir pratiques actuelles"]

        return recommendations

    def get_priority_level(self, profile: QuaternaireProfile) -> Tuple[str, str]:
        """
        Identifie le niveau prioritaire à développer.

        Args:
            profile: Profil quaternaire

        Returns:
            Tuple (niveau_name, raison)
        """
        levels_scores = [
            (profile.soma.get_overall_score(), "SOMA", profile.soma),
            (profile.psyche.get_overall_score(), "PSYCHÉ", profile.psyche),
            (profile.creel.get_overall_score(), "CRÉEL", profile.creel),
            (profile.pneuma.get_overall_score(), "PNEUMA", profile.pneuma),
        ]

        # Priorité au niveau le plus faible
        weakest = min(levels_scores, key=lambda x: x[0])

        # Mais si un niveau inférieur a des blocages, priorité
        for score, name, state in levels_scores:
            if state.blockages and state.level < weakest[2].level:
                return (name, f"Blocages fondamentaux: {', '.join(state.blockages)}")

        return (weakest[1], f"Score le plus bas: {weakest[0]:.2f}")

    def get_global_health(self, profile: QuaternaireProfile) -> float:
        """
        Calcule la santé globale du système.

        Args:
            profile: Profil quaternaire

        Returns:
            Score de santé globale (0.0-1.0)
        """
        scores = [
            profile.soma.get_overall_score(),
            profile.psyche.get_overall_score(),
            profile.creel.get_overall_score(),
            profile.pneuma.get_overall_score(),
        ]

        # Moyenne pondérée (niveaux supérieurs légèrement plus importants)
        weights = [0.2, 0.25, 0.25, 0.3]
        weighted_sum = sum(s * w for s, w in zip(scores, weights))

        # Bonus intégration
        integration_bonus = profile.integration_score * 0.1

        return min(1.0, weighted_sum + integration_bonus)


# ===== TESTS =====


def test_quaternaire_levels() -> None:
    """Test des niveaux individuels."""
    print("=== Test Niveaux Quaternaires ===\n")

    # Test SOMA
    soma = SomaLevel()
    soma_data = {
        "energy_level": 0.7,
        "physical_health": 0.8,
        "grounding": 0.6,
        "sensations": ["chaleur", "détente"],
    }
    soma_state = soma.evaluate(soma_data)
    print(f"SOMA: activation={soma_state.activation:.2f}, health={soma_state.health:.2f}")
    print(f"  Ressources: {soma_state.resources}")
    print(f"  Pratiques: {soma.get_development_practices()[:2]}")

    # Test PSYCHÉ
    psyche = PsycheLevel()
    psyche_data = {
        "emotional_state": {"joie": 0.6, "sérénité": 0.5, "anxiété": 0.2},
        "mental_clarity": 0.7,
        "cognitive_load": 0.4,
        "relationships": 0.8,
    }
    psyche_state = psyche.evaluate(psyche_data)
    print(f"\nPSYCHÉ: activation={psyche_state.activation:.2f}, health={psyche_state.health:.2f}")
    print(f"  Ressources: {psyche_state.resources}")

    # Test CRÉEL
    creel = CreelLevel()
    creel_data = {
        "creative_flow": 0.8,
        "novelty_generation": 0.6,
        "authentic_expression": 0.7,
        "inspiration_level": 0.75,
    }
    creel_state = creel.evaluate(creel_data)
    print(f"\nCRÉEL: activation={creel_state.activation:.2f}, health={creel_state.health:.2f}")
    print(f"  Ressources: {creel_state.resources}")

    # Test PNEUMA
    pneuma = PneumaLevel()
    pneuma_data = {
        "transcendence": 0.5,
        "meaning": 0.8,
        "unity_experience": 0.4,
        "wisdom": 0.7,
        "compassion": 0.8,
    }
    pneuma_state = pneuma.evaluate(pneuma_data)
    print(f"\nPNEUMA: activation={pneuma_state.activation:.2f}, health={pneuma_state.health:.2f}")
    print(f"  Ressources: {pneuma_state.resources}")

    print("\n✓ Test niveaux individuels passé!")


def test_quaternaire_system() -> None:
    """Test du système quaternaire complet."""
    print("\n=== Test Système Quaternaire ===\n")

    system = QuaternaireSystem()

    full_data = {
        "soma": {
            "energy_level": 0.7,
            "physical_health": 0.75,
            "grounding": 0.6,
            "sensations": ["bien-être"],
        },
        "psyche": {
            "emotional_state": {"joie": 0.6, "sérénité": 0.5},
            "mental_clarity": 0.7,
            "cognitive_load": 0.4,
            "relationships": 0.7,
        },
        "creel": {
            "creative_flow": 0.6,
            "novelty_generation": 0.5,
            "authentic_expression": 0.7,
            "inspiration_level": 0.6,
        },
        "pneuma": {
            "transcendence": 0.4,
            "meaning": 0.7,
            "unity_experience": 0.3,
            "wisdom": 0.6,
            "compassion": 0.7,
        },
    }

    profile = system.evaluate_full(full_data)

    print(f"Niveau dominant: {profile.dominant_level}")
    print(f"Intégration globale: {profile.integration_score:.2f}")
    print(f"Santé globale: {system.get_global_health(profile):.2f}")

    print("\nScores par niveau:")
    for level in QuaternaireLevel:
        state = profile.get_level_state(level)
        print(f"  {level.name}: {state.get_overall_score():.2f}")

    priority = system.get_priority_level(profile)
    print(f"\nNiveau prioritaire: {priority[0]} - {priority[1]}")

    recommendations = system.get_recommendations(profile)
    print("\nRecommandations:")
    for level, recs in recommendations.items():
        print(f"  {level}:")
        for rec in recs[:2]:
            print(f"    - {rec}")

    print("\n✓ Test système quaternaire passé!")


def test_quaternaire() -> None:
    """Tests complets du quaternaire."""
    test_quaternaire_levels()
    test_quaternaire_system()
    print("\n" + "=" * 50)
    print("✓ Tous les tests quaternaire passés!")


if __name__ == "__main__":
    test_quaternaire()
