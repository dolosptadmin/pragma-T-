"""
Tests unitaires pour core/quaternaire.py

Tests du système quaternaire SOMA->PSYCHE->CREEL->PNEUMA.
"""

import pytest
from core.quaternaire import (
    QuaternaireSystem,
    QuaternaireLevel,
    QuaternaireProfile,
    LevelState,
    SomaLevel,
    PsycheLevel,
    CreelLevel,
    PneumaLevel,
)


class TestLevelState:
    """Tests pour LevelState."""

    def test_valid_creation(self) -> None:
        """Test création valide."""
        state = LevelState(
            level=QuaternaireLevel.SOMA,
            activation=0.7,
            health=0.8,
            integration=0.6,
        )
        assert state.level == QuaternaireLevel.SOMA
        assert state.activation == 0.7

    def test_overall_score(self) -> None:
        """Test calcul score global."""
        state = LevelState(
            level=QuaternaireLevel.SOMA,
            activation=0.8,
            health=0.8,
            integration=0.8,
            resources=["vitalité", "robustesse"],
        )
        score = state.get_overall_score()
        assert 0 < score <= 1

    def test_blockages_impact(self) -> None:
        """Test impact des blocages."""
        with_blockages = LevelState(
            level=QuaternaireLevel.SOMA,
            activation=0.8,
            health=0.8,
            integration=0.8,
            blockages=["blocage1", "blocage2"],
        )
        without_blockages = LevelState(
            level=QuaternaireLevel.SOMA,
            activation=0.8,
            health=0.8,
            integration=0.8,
        )
        assert with_blockages.get_overall_score() < without_blockages.get_overall_score()

    def test_invalid_values(self) -> None:
        """Test valeurs invalides."""
        with pytest.raises(ValueError):
            LevelState(
                level=QuaternaireLevel.SOMA,
                activation=1.5,  # Invalid
                health=0.8,
                integration=0.6,
            )


class TestQuaternaireLevel:
    """Tests pour enum QuaternaireLevel."""

    def test_level_ordering(self) -> None:
        """Test ordre des niveaux."""
        assert QuaternaireLevel.SOMA < QuaternaireLevel.PSYCHE
        assert QuaternaireLevel.PSYCHE < QuaternaireLevel.CREEL
        assert QuaternaireLevel.CREEL < QuaternaireLevel.PNEUMA

    def test_level_comparison(self) -> None:
        """Test comparaison niveaux."""
        assert QuaternaireLevel.SOMA <= QuaternaireLevel.SOMA
        assert QuaternaireLevel.SOMA <= QuaternaireLevel.PNEUMA


class TestSomaLevel:
    """Tests pour niveau SOMA."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        soma = SomaLevel()
        assert soma.level == QuaternaireLevel.SOMA

    def test_evaluate_healthy(self) -> None:
        """Test évaluation état sain."""
        soma = SomaLevel()
        data = {
            "energy_level": 0.8,
            "physical_health": 0.85,
            "grounding": 0.7,
            "sensations": ["bien-être", "détente"],
        }
        state = soma.evaluate(data)

        assert state.activation > 0.5
        assert state.health > 0.7
        assert "vitalité" in state.resources or "robustesse" in state.resources

    def test_evaluate_depleted(self) -> None:
        """Test évaluation état épuisé."""
        soma = SomaLevel()
        data = {
            "energy_level": 0.2,
            "physical_health": 0.4,
            "grounding": 0.2,
        }
        state = soma.evaluate(data)

        assert "énergie_basse" in state.blockages
        assert "désancrage" in state.blockages

    def test_development_practices(self) -> None:
        """Test pratiques de développement."""
        soma = SomaLevel()
        practices = soma.get_development_practices()

        assert len(practices) > 0
        assert any("exercice" in p.lower() or "physique" in p.lower() for p in practices)

    def test_indicators(self) -> None:
        """Test indicateurs."""
        soma = SomaLevel()
        indicators = soma.get_indicators()

        assert "energy_level" in indicators
        assert "body_awareness" in indicators


class TestPsycheLevel:
    """Tests pour niveau PSYCHÉ."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        psyche = PsycheLevel()
        assert psyche.level == QuaternaireLevel.PSYCHE

    def test_evaluate_balanced(self) -> None:
        """Test évaluation équilibrée."""
        psyche = PsycheLevel()
        data = {
            "emotional_state": {"joie": 0.7, "sérénité": 0.6, "anxiété": 0.2},
            "mental_clarity": 0.8,
            "cognitive_load": 0.3,
            "relationships": 0.75,
        }
        state = psyche.evaluate(data)

        assert state.health > 0.6
        assert "équilibre_émotionnel" in state.resources or "clarté_mentale" in state.resources

    def test_evaluate_stressed(self) -> None:
        """Test évaluation stressé."""
        psyche = PsycheLevel()
        data = {
            "emotional_state": {"anxiété": 0.8, "colère": 0.5},
            "mental_clarity": 0.3,
            "cognitive_load": 0.9,
            "relationships": 0.3,
        }
        state = psyche.evaluate(data)

        assert "surcharge_cognitive" in state.blockages or "confusion_mentale" in state.blockages


class TestCreelLevel:
    """Tests pour niveau CRÉEL."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        creel = CreelLevel()
        assert creel.level == QuaternaireLevel.CREEL

    def test_evaluate_creative_flow(self) -> None:
        """Test évaluation en flow créatif."""
        creel = CreelLevel()
        data = {
            "creative_flow": 0.9,
            "novelty_generation": 0.7,
            "authentic_expression": 0.8,
            "inspiration_level": 0.85,
        }
        state = creel.evaluate(data)

        assert state.activation > 0.7
        assert "état_flow" in state.resources

    def test_evaluate_blocked(self) -> None:
        """Test évaluation bloqué créativement."""
        creel = CreelLevel()
        data = {
            "creative_flow": 0.2,
            "novelty_generation": 0.3,
            "authentic_expression": 0.3,
            "inspiration_level": 0.2,
        }
        state = creel.evaluate(data)

        assert "blocage_créatif" in state.blockages
        assert "manque_inspiration" in state.blockages


class TestPneumaLevel:
    """Tests pour niveau PNEUMA."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        pneuma = PneumaLevel()
        assert pneuma.level == QuaternaireLevel.PNEUMA

    def test_evaluate_connected(self) -> None:
        """Test évaluation connecté spirituellement."""
        pneuma = PneumaLevel()
        data = {
            "transcendence": 0.7,
            "meaning": 0.85,
            "unity_experience": 0.6,
            "wisdom": 0.8,
            "compassion": 0.9,
        }
        state = pneuma.evaluate(data)

        assert state.health > 0.7
        assert "sens_profond" in state.resources or "compassion_universelle" in state.resources

    def test_evaluate_disconnected(self) -> None:
        """Test évaluation déconnecté."""
        pneuma = PneumaLevel()
        data = {
            "transcendence": 0.1,
            "meaning": 0.2,
            "unity_experience": 0.1,
            "wisdom": 0.4,
            "compassion": 0.2,
        }
        state = pneuma.evaluate(data)

        assert "crise_sens" in state.blockages
        assert "fermeture_coeur" in state.blockages


class TestQuaternaireSystem:
    """Tests pour système quaternaire complet."""

    def test_initialization(self) -> None:
        """Test initialisation système."""
        system = QuaternaireSystem()
        assert len(system.levels) == 4
        assert system.soma is not None
        assert system.psyche is not None
        assert system.creel is not None
        assert system.pneuma is not None

    def test_evaluate_full(self) -> None:
        """Test évaluation complète."""
        system = QuaternaireSystem()

        data = {
            "soma": {
                "energy_level": 0.7,
                "physical_health": 0.75,
                "grounding": 0.6,
            },
            "psyche": {
                "emotional_state": {"joie": 0.6},
                "mental_clarity": 0.7,
                "cognitive_load": 0.4,
                "relationships": 0.7,
            },
            "creel": {
                "creative_flow": 0.6,
                "authentic_expression": 0.7,
            },
            "pneuma": {
                "meaning": 0.7,
                "wisdom": 0.6,
                "compassion": 0.7,
            },
        }

        profile = system.evaluate_full(data)

        assert isinstance(profile, QuaternaireProfile)
        assert profile.dominant_level is not None
        assert 0 <= profile.integration_score <= 1

    def test_evaluate_level(self) -> None:
        """Test évaluation niveau spécifique."""
        system = QuaternaireSystem()

        state = system.evaluate_level(
            QuaternaireLevel.SOMA,
            {"energy_level": 0.8, "physical_health": 0.9}
        )

        assert state.level == QuaternaireLevel.SOMA
        assert state.activation > 0

    def test_get_recommendations(self) -> None:
        """Test recommandations."""
        system = QuaternaireSystem()

        # Profil avec niveau faible
        data = {
            "soma": {"energy_level": 0.8, "physical_health": 0.8, "grounding": 0.7},
            "psyche": {"mental_clarity": 0.3, "cognitive_load": 0.9},  # Faible
            "creel": {"creative_flow": 0.7, "authentic_expression": 0.7},
            "pneuma": {"meaning": 0.7, "compassion": 0.7},
        }

        profile = system.evaluate_full(data)
        recommendations = system.get_recommendations(profile)

        assert "PSYCHÉ" in recommendations
        assert len(recommendations["PSYCHÉ"]) > 0

    def test_get_priority_level(self) -> None:
        """Test identification niveau prioritaire."""
        system = QuaternaireSystem()

        data = {
            "soma": {"energy_level": 0.2, "physical_health": 0.3},  # Très faible
            "psyche": {"mental_clarity": 0.7},
            "creel": {"creative_flow": 0.7},
            "pneuma": {"meaning": 0.7},
        }

        profile = system.evaluate_full(data)
        priority_level, reason = system.get_priority_level(profile)

        # SOMA devrait être prioritaire car fondamental et faible
        assert priority_level == "SOMA"

    def test_get_global_health(self) -> None:
        """Test calcul santé globale."""
        system = QuaternaireSystem()

        data = {
            "soma": {"energy_level": 0.8, "physical_health": 0.8, "grounding": 0.7},
            "psyche": {"mental_clarity": 0.7, "relationships": 0.8},
            "creel": {"creative_flow": 0.7, "authentic_expression": 0.8},
            "pneuma": {"meaning": 0.8, "compassion": 0.8, "wisdom": 0.7},
        }

        profile = system.evaluate_full(data)
        global_health = system.get_global_health(profile)

        assert 0 <= global_health <= 1
        assert global_health > 0.5  # Profil relativement sain


class TestQuaternaireIntegration:
    """Tests d'intégration du système quaternaire."""

    def test_level_progression(self) -> None:
        """Test progression à travers les niveaux."""
        system = QuaternaireSystem()

        # Simulation progression développement
        stages = [
            # Stage 1: Focus SOMA
            {
                "soma": {"energy_level": 0.9, "physical_health": 0.85},
                "psyche": {"mental_clarity": 0.5},
                "creel": {"creative_flow": 0.3},
                "pneuma": {"meaning": 0.3},
            },
            # Stage 2: SOMA + PSYCHÉ
            {
                "soma": {"energy_level": 0.85, "physical_health": 0.85},
                "psyche": {"mental_clarity": 0.8, "relationships": 0.75},
                "creel": {"creative_flow": 0.5},
                "pneuma": {"meaning": 0.4},
            },
            # Stage 3: Intégration complète
            {
                "soma": {"energy_level": 0.8, "physical_health": 0.8, "grounding": 0.8},
                "psyche": {"mental_clarity": 0.8, "relationships": 0.8},
                "creel": {"creative_flow": 0.8, "authentic_expression": 0.8},
                "pneuma": {"meaning": 0.8, "compassion": 0.8, "wisdom": 0.75},
            },
        ]

        profiles = [system.evaluate_full(data) for data in stages]

        # L'intégration devrait augmenter
        assert profiles[2].integration_score >= profiles[0].integration_score

        # La santé globale devrait augmenter
        healths = [system.get_global_health(p) for p in profiles]
        assert healths[2] >= healths[0]

    def test_blockage_cascades(self) -> None:
        """Test cascade des blocages."""
        system = QuaternaireSystem()

        # Blocage au niveau SOMA affecte les niveaux supérieurs
        data = {
            "soma": {"energy_level": 0.1, "physical_health": 0.2},
            "psyche": {"mental_clarity": 0.4},  # Affecté par SOMA faible
            "creel": {"creative_flow": 0.3},
            "pneuma": {"meaning": 0.4},
        }

        profile = system.evaluate_full(data)

        # SOMA devrait être prioritaire
        priority, _ = system.get_priority_level(profile)
        assert priority == "SOMA"

        # Recommandations devraient adresser SOMA en premier
        recommendations = system.get_recommendations(profile)
        assert len(recommendations["SOMA"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
