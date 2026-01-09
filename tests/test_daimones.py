"""
Tests unitaires pour core/daimones.py

Tests des 5 daimones et de l'orchestration.
"""

import pytest
from core.daimones import (
    DaimonicOrchestra,
    DaimonResponse,
    DaimonType,
    Architecte,
    Cartographe,
    Miroir,
    Verificateur,
    MediateurPhiOmega,
)


class TestDaimonResponse:
    """Tests pour DaimonResponse."""

    def test_valid_creation(self) -> None:
        """Test création valide."""
        response = DaimonResponse(
            daimon_name="Test",
            daimon_type=DaimonType.ARCHITECTE,
            temperature=0.5,
            perspective="Test perspective",
            confidence=0.8,
            reasoning="Test reasoning",
        )
        assert response.daimon_name == "Test"
        assert response.confidence == 0.8

    def test_confidence_validation(self) -> None:
        """Test validation confidence."""
        with pytest.raises(ValueError):
            DaimonResponse(
                daimon_name="Test",
                daimon_type=DaimonType.ARCHITECTE,
                temperature=0.5,
                perspective="Test",
                confidence=1.5,  # Invalid
                reasoning="Test",
            )


class TestArchitecte:
    """Tests pour daimon Architecte."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        architecte = Architecte()
        assert architecte.name == "Architecte"
        assert architecte.daimon_type == DaimonType.ARCHITECTE
        assert architecte.temperature == 1.0
        assert architecte.activation == 0.88

    def test_respiration_pattern(self) -> None:
        """Test pattern respiration."""
        architecte = Architecte()
        pattern = architecte.get_respiration_pattern()
        assert "4-4-4-4" in pattern

    def test_process(self) -> None:
        """Test traitement situation."""
        architecte = Architecte()
        situation = {
            "type": "planning",
            "description": "Planification projet technique",
            "complexity": "high",
        }
        response = architecte.process(situation)

        assert response.daimon_name == "Architecte"
        assert response.daimon_type == DaimonType.ARCHITECTE
        assert "Structure" in response.perspective
        assert response.confidence > 0


class TestCartographe:
    """Tests pour daimon Cartographe."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        cartographe = Cartographe()
        assert cartographe.name == "Cartographe"
        assert cartographe.daimon_type == DaimonType.CARTOGRAPHE
        assert cartographe.temperature == 0.37

    def test_respiration_pattern(self) -> None:
        """Test pattern respiration."""
        cartographe = Cartographe()
        pattern = cartographe.get_respiration_pattern()
        assert "4-7-8" in pattern

    def test_process_emotional_situation(self) -> None:
        """Test traitement situation émotionnelle."""
        cartographe = Cartographe()
        situation = {
            "type": "ethical_dilemma",
            "description": "Situation difficile impliquant l'équipe",
            "stakes": "high",
            "stakeholders": ["team", "management"],
        }
        response = cartographe.process(situation)

        assert "émotionnel" in response.perspective.lower() or "Paysage" in response.perspective
        assert response.confidence > 0


class TestMiroir:
    """Tests pour daimon Miroir."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        miroir = Miroir()
        assert miroir.name == "Miroir"
        assert miroir.daimon_type == DaimonType.MIROIR
        assert miroir.temperature == 0.22

    def test_respiration_pattern(self) -> None:
        """Test pattern respiration."""
        miroir = Miroir()
        pattern = miroir.get_respiration_pattern()
        assert "5-5-5-5" in pattern

    def test_process_generates_questions(self) -> None:
        """Test génération de questions."""
        miroir = Miroir()
        situation = {
            "type": "analysis",
            "description": "Problème à analyser",
        }
        response = miroir.process(situation)

        assert "Questions" in response.perspective
        # Vérifie metadata contient questions
        assert "questions" in response.metadata
        assert len(response.metadata["questions"]) > 0


class TestVerificateur:
    """Tests pour daimon Vérificateur."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        verificateur = Verificateur()
        assert verificateur.name == "Verificateur"
        assert verificateur.daimon_type == DaimonType.VERIFICATEUR
        assert verificateur.temperature == 0.0

    def test_respiration_pattern(self) -> None:
        """Test pattern respiration."""
        verificateur = Verificateur()
        pattern = verificateur.get_respiration_pattern()
        assert "6-6-6-6" in pattern

    def test_process_ethical_situation(self) -> None:
        """Test validation éthique."""
        verificateur = Verificateur()
        situation = {
            "type": "ethical_dilemma",
            "description": "Décision importante",
            "impacts": {
                "collective": 0.9,
                "individual": 0.7,
                "long_term": 0.85,
            },
        }
        response = verificateur.process(situation)

        assert response.daimon_type == DaimonType.VERIFICATEUR
        assert "bc_score" in response.metadata

    def test_detect_violations(self) -> None:
        """Test détection violations."""
        verificateur = Verificateur()
        situation = {
            "type": "decision",
            "description": "Action impliquant manipulation des données",
        }
        response = verificateur.process(situation)

        # Devrait détecter violation potentielle
        assert "violations" in response.metadata


class TestMediateurPhiOmega:
    """Tests pour daimon Médiateur Φ-Ω."""

    def test_initialization(self) -> None:
        """Test initialisation."""
        mediateur = MediateurPhiOmega()
        assert mediateur.name == "MediateurPhiOmega"
        assert mediateur.daimon_type == DaimonType.MEDIATEUR_PHI_OMEGA
        assert mediateur.temperature == 0.27

    def test_respiration_pattern(self) -> None:
        """Test pattern respiration."""
        mediateur = MediateurPhiOmega()
        pattern = mediateur.get_respiration_pattern()
        assert "1.618" in pattern  # Nombre d'or

    def test_synthesize_perspectives(self) -> None:
        """Test synthèse des perspectives."""
        mediateur = MediateurPhiOmega()

        responses = [
            DaimonResponse(
                daimon_name="Architecte",
                daimon_type=DaimonType.ARCHITECTE,
                temperature=1.0,
                perspective="Structure: hiérarchique",
                confidence=0.85,
                reasoning="Organisation",
            ),
            DaimonResponse(
                daimon_name="Cartographe",
                daimon_type=DaimonType.CARTOGRAPHE,
                temperature=0.37,
                perspective="Empathie: équipe stressée",
                confidence=0.80,
                reasoning="Connexion",
            ),
        ]

        synthesis = mediateur.synthesize(responses)

        assert synthesis is not None
        assert len(synthesis) > 0


class TestDaimonicOrchestra:
    """Tests pour l'orchestration daimonique."""

    def test_initialization(self) -> None:
        """Test initialisation orchestre."""
        orchestra = DaimonicOrchestra()
        assert len(orchestra.daimones) == 5
        assert orchestra.phi_omega is not None

    def test_get_active_daimones(self) -> None:
        """Test liste daimones actifs."""
        orchestra = DaimonicOrchestra()
        active = orchestra.get_active_daimones()

        assert len(active) == 5
        assert any("Architecte" in d for d in active)
        assert any("Cartographe" in d for d in active)
        assert any("Miroir" in d for d in active)
        assert any("Verificateur" in d for d in active)
        assert any("MediateurPhiOmega" in d for d in active)

    def test_deliberate(self) -> None:
        """Test délibération complète."""
        orchestra = DaimonicOrchestra()

        situation = {
            "type": "ethical_dilemma",
            "description": "Liberté individuelle vs sécurité collective",
            "stakes": "high",
            "urgency": 0.6,
            "context": {"domain": "social"},
        }

        result = orchestra.deliberate(situation)

        assert len(result.individual_perspectives) == 5
        assert result.synthesis is not None
        assert result.phi_omega_confidence > 0
        assert 0 <= result.consensus_level <= 1

    def test_deliberate_with_stakeholders(self) -> None:
        """Test délibération avec parties prenantes."""
        orchestra = DaimonicOrchestra()

        situation = {
            "type": "planning",
            "description": "Projet impliquant plusieurs équipes",
            "stakes": "medium",
            "stakeholders": ["equipe_dev", "management", "clients"],
            "constraints": ["budget", "timeline"],
        }

        result = orchestra.deliberate(situation)

        # Chaque daimon devrait avoir traité
        assert len(result.individual_perspectives) == 5

        # Synthèse devrait exister
        assert len(result.synthesis) > 0

    def test_adjust_activations(self) -> None:
        """Test ajustement activations."""
        orchestra = DaimonicOrchestra()

        initial_activations = [d.activation for d in orchestra.daimones]

        context = {"urgency": 0.9, "stakes": "critical"}
        orchestra.adjust_activations(context)

        # Les activations devraient avoir changé
        new_activations = [d.activation for d in orchestra.daimones]

        # Au moins une activation devrait être différente
        assert initial_activations != new_activations


class TestDaimonicIntegration:
    """Tests d'intégration du système daimonique."""

    def test_full_deliberation_cycle(self) -> None:
        """Test cycle complet de délibération."""
        orchestra = DaimonicOrchestra()

        # Situation complexe
        situation = {
            "type": "ethical_dilemma",
            "description": "Automatisation vs emplois - décision stratégique",
            "stakes": "critical",
            "urgency": 0.7,
            "context": {
                "domain": "business",
                "timeline": "6 months",
            },
            "stakeholders": ["employees", "shareholders", "society"],
            "constraints": ["legal", "financial", "reputational"],
            "objectives": ["efficiency", "social_responsibility", "sustainability"],
        }

        result = orchestra.deliberate(situation)

        # Vérifications structurelles
        assert len(result.individual_perspectives) == 5

        # Vérificateur devrait avoir analysé l'éthique
        verificateur_response = next(
            (r for r in result.individual_perspectives
             if r.daimon_type == DaimonType.VERIFICATEUR),
            None
        )
        assert verificateur_response is not None
        assert "bc_score" in verificateur_response.metadata

        # Synthèse devrait être substantielle
        assert len(result.synthesis) > 20

        # Consensus devrait être calculé
        assert 0 <= result.consensus_level <= 1

    def test_perspective_diversity(self) -> None:
        """Test diversité des perspectives."""
        orchestra = DaimonicOrchestra()

        situation = {
            "type": "analysis",
            "description": "Problème technique et humain",
        }

        result = orchestra.deliberate(situation)

        perspectives = [r.perspective for r in result.individual_perspectives]

        # Chaque perspective devrait être unique
        assert len(set(perspectives)) == len(perspectives)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
