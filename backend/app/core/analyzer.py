"""
Core Case Strength Analyzer
Evaluates cases against California CCP §527.6 requirements
"""

from dataclasses import dataclass
from typing import List, Dict, Any
from app.core.legal_requirements import LEGAL_REQUIREMENTS, RequirementType


@dataclass
class CaseInput:
    """Input data for case analysis"""
    harassment_type: str
    num_incidents: int
    incident_descriptions: List[str]
    most_recent_incident_days_ago: int
    evidence_types: List[str]
    has_police_report: bool
    has_witnesses: bool
    num_witnesses: int
    has_documentation: bool
    prior_relationship: str
    physical_violence_occurred: bool
    threats_made: bool
    impact_on_daily_life: str
    emotional_distress_description: str
    respondent_stopped_after_told: bool
    escalating_pattern: bool


class CaseStrengthAnalyzer:
    """Analyzes case strength based on legal requirements"""
    
    def __init__(self):
        self.requirements = LEGAL_REQUIREMENTS
    
    def analyze(self, case: CaseInput) -> Dict[str, Any]:
        """
        Main analysis method
        Returns comprehensive assessment of case strength
        """
        # Assess each legal requirement
        requirement_assessments = self._assess_requirements(case)
        
        # Calculate strength scores
        strength_score = self._calculate_strength_score(requirement_assessments, case)
        evidence_score = self._calculate_evidence_score(case)
        
        # Determine overall assessment
        overall_assessment = self._determine_overall_assessment(strength_score)
        
        # Generate recommendations
        strengths = self._identify_strengths(case, requirement_assessments)
        weaknesses = self._identify_weaknesses(case, requirement_assessments)
        recommendations = self._generate_recommendations(case, strength_score, weaknesses)
        next_steps = self._generate_next_steps(case, strength_score)
        
        # Generate case summary
        case_summary = self._generate_case_summary(
            case, strength_score, overall_assessment, requirement_assessments
        )
        
        return {
            "overall_assessment": overall_assessment,
            "strength_score": round(strength_score, 1),
            "evidence_score": round(evidence_score, 1),
            "legal_requirements": requirement_assessments,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "recommendations": recommendations,
            "next_steps": next_steps,
            "case_summary": case_summary
        }
    
    def _assess_requirements(self, case: CaseInput) -> List[Dict[str, Any]]:
        """Assess each legal requirement"""
        assessments = []
        
        for req_key, requirement in self.requirements.items():
            assessment = self._assess_single_requirement(case, requirement)
            assessments.append(assessment)
        
        return assessments
    
    def _assess_single_requirement(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess a single legal requirement"""
        req_type = requirement.requirement_type
        
        if req_type == RequirementType.COURSE_OF_CONDUCT:
            return self._assess_course_of_conduct(case, requirement)
        elif req_type == RequirementType.KNOWING_AND_WILLFUL:
            return self._assess_knowing_willful(case, requirement)
        elif req_type == RequirementType.DIRECTED_AT_SPECIFIC_PERSON:
            return self._assess_directed_at_person(case, requirement)
        elif req_type == RequirementType.SERIOUSLY_ALARMS:
            return self._assess_seriously_alarms(case, requirement)
        elif req_type == RequirementType.NO_LEGITIMATE_PURPOSE:
            return self._assess_no_legitimate_purpose(case, requirement)
        elif req_type == RequirementType.REASONABLE_PERSON_DISTRESS:
            return self._assess_reasonable_person_distress(case, requirement)
        elif req_type == RequirementType.ACTUAL_DISTRESS:
            return self._assess_actual_distress(case, requirement)
        elif req_type == RequirementType.UNLAWFUL_VIOLENCE:
            return self._assess_unlawful_violence(case, requirement)
        elif req_type == RequirementType.CREDIBLE_THREAT:
            return self._assess_credible_threat(case, requirement)
        else:
            return {
                "requirement": {
                    "name": requirement.name,
                    "citation": requirement.statute_citation,
                    "description": requirement.description,
                    "weight": requirement.weight,
                    "required": requirement.required
                },
                "met": False,
                "confidence": 0.0,
                "reasoning": "Requirement not assessed",
                "evidence": []
            }
    
    def _assess_course_of_conduct(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess course of conduct requirement"""
        # Pattern typically requires 2+ incidents
        has_pattern = case.num_incidents >= 2
        
        # Recent incidents are stronger
        recency_score = max(0, 1.0 - (case.most_recent_incident_days_ago / 180))
        
        # Escalating pattern strengthens case
        escalation_bonus = 0.2 if case.escalating_pattern else 0.0
        
        confidence = min(1.0, (0.6 if has_pattern else 0.2) + (recency_score * 0.2) + escalation_bonus)
        met = confidence >= 0.5
        
        evidence = []
        if case.num_incidents >= 2:
            evidence.append(f"{case.num_incidents} separate incidents documented")
        if case.escalating_pattern:
            evidence.append("Escalating pattern of behavior")
        if case.most_recent_incident_days_ago <= 30:
            evidence.append("Recent incidents (within 30 days)")
        
        reasoning = f"Course of conduct requires a pattern of behavior over time. "
        if case.num_incidents >= 2:
            reasoning += f"Your case shows {case.num_incidents} documented incidents, which establishes a pattern. "
        else:
            reasoning += f"Your case shows only {case.num_incidents} incident(s). Courts typically require 2+ incidents to establish a pattern. "
        
        if case.most_recent_incident_days_ago > 180:
            reasoning += f"However, the most recent incident was {case.most_recent_incident_days_ago} days ago, which may weaken the case due to staleness. "
        
        if case.escalating_pattern:
            reasoning += "The escalating pattern strengthens your case."
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_knowing_willful(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess knowing and willful requirement"""
        # If respondent didn't stop when told, suggests willful intent
        willful_score = 0.5 if not case.respondent_stopped_after_told else 0.3
        
        # Multiple incidents suggest deliberate pattern
        if case.num_incidents >= 2:
            willful_score += 0.3
        
        # Threats or violence suggest intentional harm
        if case.threats_made or case.physical_violence_occurred:
            willful_score += 0.2
        
        confidence = min(1.0, willful_score)
        met = confidence >= 0.5
        
        evidence = []
        if not case.respondent_stopped_after_told:
            evidence.append("Continued harassment after being asked to stop")
        if case.num_incidents >= 2:
            evidence.append("Repeated incidents indicate deliberate pattern")
        
        reasoning = "The harassment must be knowing and willful (deliberate). "
        if not case.respondent_stopped_after_told:
            reasoning += "The fact that the harassment continued after you asked them to stop suggests willful intent. "
        else:
            reasoning += "The respondent stopped when asked, which may suggest the conduct was not fully willful. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_directed_at_person(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess directed at specific person requirement"""
        # If there are specific incident descriptions, it's likely directed
        has_specific_incidents = len(case.incident_descriptions) > 0
        
        # Prior relationship suggests targeting
        has_relationship = case.prior_relationship != "stranger"
        
        confidence = 0.9 if (has_specific_incidents or has_relationship) else 0.5
        met = confidence >= 0.5
        
        evidence = []
        if has_specific_incidents:
            evidence.append("Specific incidents targeting you")
        if has_relationship:
            evidence.append(f"Prior relationship ({case.prior_relationship}) indicates targeting")
        
        reasoning = "The harassment must be directed at a specific person. "
        if has_specific_incidents:
            reasoning += "Your detailed incident descriptions show the harassment was specifically directed at you. "
        else:
            reasoning += "Ensure your incident descriptions clearly show you were the target. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_seriously_alarms(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess seriously alarms requirement"""
        # Threats and violence strongly indicate serious alarm
        alarm_score = 0.0
        if case.threats_made:
            alarm_score += 0.4
        if case.physical_violence_occurred:
            alarm_score += 0.5
        if case.escalating_pattern:
            alarm_score += 0.2
        if case.impact_on_daily_life == "severe":
            alarm_score += 0.3
        elif case.impact_on_daily_life == "moderate":
            alarm_score += 0.15
        
        confidence = min(1.0, alarm_score)
        met = confidence >= 0.5
        
        evidence = []
        if case.threats_made:
            evidence.append("Threats were made")
        if case.physical_violence_occurred:
            evidence.append("Physical violence occurred")
        if case.impact_on_daily_life == "severe":
            evidence.append("Severe impact on daily life")
        
        reasoning = "The conduct must seriously alarm, annoy, or harass (beyond trivial annoyance). "
        if case.threats_made or case.physical_violence_occurred:
            reasoning += "Threats or physical violence clearly meet this standard. "
        elif case.impact_on_daily_life == "severe":
            reasoning += "The severe impact on your daily life suggests the conduct goes beyond trivial annoyance. "
        else:
            reasoning += "Ensure your incident descriptions emphasize the serious nature of the harassment. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_no_legitimate_purpose(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess no legitimate purpose requirement"""
        # Most harassment cases meet this - it's usually met unless it's lawful business
        # If there's a prior relationship that's not business-related, likely no legitimate purpose
        confidence = 0.8  # Usually met unless it's clearly lawful business activity
        met = True
        
        evidence = ["Harassment serves no legitimate purpose"]
        
        reasoning = "The conduct must serve no legitimate purpose. "
        if case.prior_relationship in ["neighbor", "coworker", "acquaintance"]:
            reasoning += "The harassment appears to serve no legitimate business or personal purpose. "
        else:
            reasoning += "Unless this involves lawful business activity, this requirement is typically met. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_reasonable_person_distress(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess reasonable person distress requirement (objective test)"""
        # Threats, violence, and severe impact suggest reasonable person would be distressed
        distress_score = 0.0
        if case.threats_made:
            distress_score += 0.4
        if case.physical_violence_occurred:
            distress_score += 0.5
        if case.impact_on_daily_life == "severe":
            distress_score += 0.3
        elif case.impact_on_daily_life == "moderate":
            distress_score += 0.2
        if case.num_incidents >= 3:
            distress_score += 0.2
        
        confidence = min(1.0, distress_score)
        met = confidence >= 0.5
        
        evidence = []
        if case.threats_made:
            evidence.append("Threats would distress a reasonable person")
        if case.physical_violence_occurred:
            evidence.append("Physical violence would distress a reasonable person")
        if case.impact_on_daily_life == "severe":
            evidence.append("Severe impact indicates substantial distress")
        
        reasoning = "A reasonable person must experience substantial emotional distress from this conduct (objective test). "
        if case.threats_made or case.physical_violence_occurred:
            reasoning += "Threats or physical violence would clearly cause a reasonable person substantial distress. "
        elif case.impact_on_daily_life == "severe":
            reasoning += "The severe impact suggests a reasonable person would experience substantial distress. "
        else:
            reasoning += "Emphasize in your filing how a reasonable person would be distressed by this conduct. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_actual_distress(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess actual distress requirement (subjective test)"""
        # Based on impact description and emotional distress description
        distress_score = 0.0
        
        # Impact level
        if case.impact_on_daily_life == "severe":
            distress_score += 0.5
        elif case.impact_on_daily_life == "moderate":
            distress_score += 0.3
        elif case.impact_on_daily_life == "mild":
            distress_score += 0.1
        
        # Emotional distress description quality
        distress_desc = case.emotional_distress_description.lower()
        if any(word in distress_desc for word in ["anxiety", "fear", "afraid", "scared", "terrified"]):
            distress_score += 0.2
        if any(word in distress_desc for word in ["sleep", "insomnia", "can't sleep"]):
            distress_score += 0.15
        if any(word in distress_desc for word in ["panic", "attack", "ptsd"]):
            distress_score += 0.15
        
        confidence = min(1.0, distress_score)
        met = confidence >= 0.5
        
        evidence = []
        if case.impact_on_daily_life == "severe":
            evidence.append("Severe impact on daily life")
        if len(case.emotional_distress_description) > 50:
            evidence.append("Detailed description of emotional distress")
        
        reasoning = "You must actually experience substantial emotional distress (subjective test). "
        if case.impact_on_daily_life == "severe":
            reasoning += f"Your description of '{case.impact_on_daily_life}' impact suggests substantial distress. "
        else:
            reasoning += "Be specific in your filing about how this has affected you emotionally and physically. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_unlawful_violence(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess unlawful violence requirement"""
        confidence = 0.9 if case.physical_violence_occurred else 0.0
        met = case.physical_violence_occurred
        
        evidence = []
        if case.physical_violence_occurred:
            evidence.append("Physical violence occurred")
        
        reasoning = "Unlawful violence requires physical harm or attempt to cause physical harm. "
        if case.physical_violence_occurred:
            reasoning += "Physical violence occurred, which strongly supports your case. "
        else:
            reasoning += "No physical violence reported. This is an alternative path to obtaining a restraining order. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _assess_credible_threat(
        self, case: CaseInput, requirement: Any
    ) -> Dict[str, Any]:
        """Assess credible threat requirement"""
        confidence = 0.8 if case.threats_made else 0.0
        met = case.threats_made
        
        evidence = []
        if case.threats_made:
            evidence.append("Threats were made")
            if "text_messages" in case.evidence_types or "emails" in case.evidence_types:
                evidence.append("Threats documented in writing")
        
        reasoning = "Credible threat requires a statement that would place a reasonable person in fear, with apparent ability to carry out. "
        if case.threats_made:
            reasoning += "Threats were made, which supports this requirement. "
        else:
            reasoning += "No threats reported. This is an alternative path to obtaining a restraining order. "
        
        return {
            "requirement": {
                "name": requirement.name,
                "citation": requirement.statute_citation,
                "description": requirement.description,
                "weight": requirement.weight,
                "required": requirement.required
            },
            "met": met,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "evidence": evidence
        }
    
    def _calculate_strength_score(
        self, requirement_assessments: List[Dict], case: CaseInput
    ) -> float:
        """Calculate overall strength score (0-100)"""
        total_score = 0.0
        total_weight = 0.0
        
        # Score based on course of conduct path
        course_of_conduct_met = any(
            req["requirement"]["name"] == "Course of Conduct" and req["met"]
            for req in requirement_assessments
        )
        
        # Or alternative paths (violence or threat)
        violence_met = any(
            req["requirement"]["name"] == "Unlawful Violence" and req["met"]
            for req in requirement_assessments
        )
        threat_met = any(
            req["requirement"]["name"] == "Credible Threat of Violence" and req["met"]
            for req in requirement_assessments
        )
        
        # If alternative path met, use that
        if violence_met or threat_met:
            for req in requirement_assessments:
                if req["requirement"]["name"] in ["Unlawful Violence", "Credible Threat of Violence"]:
                    weight = req["requirement"]["weight"]
                    confidence = req["confidence"]
                    total_score += weight * confidence * 100
                    total_weight += weight
        
        # Otherwise, use course of conduct path
        if course_of_conduct_met or (not violence_met and not threat_met):
            for req in requirement_assessments:
                req_name = req["requirement"]["name"]
                # Skip alternative paths if using course of conduct
                if req_name in ["Unlawful Violence", "Credible Threat of Violence"]:
                    continue
                
                weight = req["requirement"]["weight"]
                confidence = req["confidence"]
                total_score += weight * confidence * 100
                total_weight += weight
        
        # Normalize score
        if total_weight > 0:
            base_score = total_score / total_weight
        else:
            base_score = 0.0
        
        # Evidence bonus (up to 15 points)
        evidence_bonus = self._calculate_evidence_score(case) * 0.15
        
        # Recency penalty/bonus
        if case.most_recent_incident_days_ago > 180:
            recency_penalty = min(10, (case.most_recent_incident_days_ago - 180) / 30)
            base_score -= recency_penalty
        
        final_score = min(100, max(0, base_score + evidence_bonus))
        return final_score
    
    def _calculate_evidence_score(self, case: CaseInput) -> float:
        """Calculate evidence strength score (0-100)"""
        score = 0.0
        
        # Police report is very strong
        if case.has_police_report:
            score += 30.0
        
        # Witnesses add strength
        if case.has_witnesses:
            score += min(25.0, case.num_witnesses * 10.0)
        
        # Documentation
        if case.has_documentation:
            score += 20.0
        
        # Evidence types
        evidence_type_scores = {
            "text_messages": 10.0,
            "emails": 10.0,
            "voicemails": 8.0,
            "social_media": 8.0,
            "photos_videos": 15.0,
            "witness_statements": 12.0,
            "medical_records": 10.0,
            "security_footage": 15.0,
        }
        
        for evidence_type in case.evidence_types:
            score += evidence_type_scores.get(evidence_type, 5.0)
        
        return min(100.0, score)
    
    def _determine_overall_assessment(self, strength_score: float) -> str:
        """Determine overall assessment category"""
        if strength_score >= 75:
            return "Strong Case"
        elif strength_score >= 60:
            return "Moderate-Strong Case"
        elif strength_score >= 50:
            return "Moderate Case"
        elif strength_score >= 35:
            return "Weak-Moderate Case"
        else:
            return "Weak Case"
    
    def _identify_strengths(
        self, case: CaseInput, requirement_assessments: List[Dict]
    ) -> List[Dict[str, Any]]:
        """Identify case strengths"""
        strengths = []
        
        if case.has_police_report:
            strengths.append({
                "factor": "Police Report",
                "evidence": ["Official police documentation"],
                "explanation": "Police report provides strong third-party verification of incidents"
            })
        
        if case.has_witnesses and case.num_witnesses > 0:
            strengths.append({
                "factor": f"{case.num_witnesses} Witness(es)",
                "evidence": [f"{case.num_witnesses} witness(es) can corroborate your account"],
                "explanation": "Witness testimony strengthens your case significantly"
            })
        
        if case.num_incidents >= 3:
            strengths.append({
                "factor": "Multiple Incidents",
                "evidence": [f"{case.num_incidents} documented incidents"],
                "explanation": "Multiple incidents establish a clear pattern of harassment"
            })
        
        if case.escalating_pattern:
            strengths.append({
                "factor": "Escalating Pattern",
                "evidence": ["Behavior is getting worse over time"],
                "explanation": "Escalating pattern shows the harassment is serious and ongoing"
            })
        
        if case.threats_made or case.physical_violence_occurred:
            strengths.append({
                "factor": "Threats or Violence",
                "evidence": ["Threats or physical violence occurred"],
                "explanation": "Threats or violence strongly support your case"
            })
        
        return strengths
    
    def _identify_weaknesses(
        self, case: CaseInput, requirement_assessments: List[Dict]
    ) -> List[Dict[str, Any]]:
        """Identify case weaknesses"""
        weaknesses = []
        
        if case.num_incidents == 1:
            weaknesses.append({
                "concern": "Single Incident",
                "reason": "Courts typically require 2+ incidents to establish a pattern of harassment",
                "mitigation": "Document any additional incidents. Even minor incidents count. Keep a detailed log going forward."
            })
        
        if case.most_recent_incident_days_ago > 180:
            weaknesses.append({
                "concern": "Stale Claims",
                "reason": f"Most recent incident was {case.most_recent_incident_days_ago} days ago. Courts may view this as stale.",
                "mitigation": "If harassment continues, document new incidents. If it stopped, explain why you're filing now (e.g., new fear, change in circumstances)."
            })
        
        if not case.has_documentation and len(case.evidence_types) == 0:
            weaknesses.append({
                "concern": "Lack of Documentation",
                "reason": "You have little to no documented evidence of the harassment",
                "mitigation": "Start documenting everything: save texts/emails, take screenshots, write detailed notes with dates/times, file a police report if appropriate."
            })
        
        if not case.has_police_report and case.num_incidents >= 2:
            weaknesses.append({
                "concern": "No Police Report",
                "reason": "Police reports provide strong third-party verification",
                "mitigation": "Consider filing a police report for recent incidents. This creates an official record."
            })
        
        if case.respondent_stopped_after_told and case.num_incidents == 1:
            weaknesses.append({
                "concern": "Respondent Stopped When Asked",
                "reason": "If the respondent stopped when asked, it may suggest the conduct wasn't fully willful",
                "mitigation": "Emphasize the impact the single incident had on you, and explain why you still need protection."
            })
        
        if case.impact_on_daily_life == "mild":
            weaknesses.append({
                "concern": "Mild Impact",
                "reason": "The law requires 'substantial' emotional distress. Mild impact may not meet this standard.",
                "mitigation": "Be more specific about how this has affected you. Have you changed your routine? Lost sleep? Avoided certain places? These details matter."
            })
        
        return weaknesses
    
    def _generate_recommendations(
        self, case: CaseInput, strength_score: float, weaknesses: List[Dict]
    ) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if strength_score >= 70:
            recommendations.append(
                "Your case appears to meet the legal requirements for a civil harassment restraining order."
            )
            recommendations.append(
                "Proceed with filing Form CH-100 as soon as possible. File at your local superior court."
            )
            recommendations.append(
                "Keep a detailed log of all incidents going forward, including dates, times, and descriptions."
            )
        elif strength_score >= 50:
            recommendations.append(
                "Your case has moderate strength. Some areas need strengthening before filing."
            )
            recommendations.append(
                "Consider waiting 1-2 weeks to document additional incidents if harassment continues."
            )
            recommendations.append(
                "File a police report for recent incidents to create an official record."
            )
            recommendations.append(
                "Gather all evidence you have: screenshots, texts, emails, witness contact information."
            )
        else:
            recommendations.append(
                "Your case currently has weak strength. Strengthen your evidence before filing."
            )
            recommendations.append(
                "Document all future incidents in detail. Keep a log with dates, times, locations, and witnesses."
            )
            recommendations.append(
                "File a police report if you feel safe doing so. This creates an official record."
            )
            recommendations.append(
                "Wait to file until you have 2+ documented incidents and stronger evidence."
            )
            recommendations.append(
                "Consider consulting with a free legal aid organization before filing."
            )
        
        # Add weakness-specific recommendations
        for weakness in weaknesses:
            if weakness["concern"] == "Single Incident":
                recommendations.append(
                    "CRITICAL: Document any additional incidents, no matter how minor. Courts need a pattern."
                )
            elif weakness["concern"] == "Stale Claims":
                recommendations.append(
                    "If harassment has stopped, explain in your filing why you need protection now."
                )
        
        recommendations.append(
            "Review your local court's self-help resources for filing instructions."
        )
        recommendations.append(
            "This assessment is educational only. Consult with a licensed attorney for legal advice specific to your case."
        )
        
        return recommendations
    
    def _generate_next_steps(
        self, case: CaseInput, strength_score: float
    ) -> List[Dict[str, Any]]:
        """Generate next steps"""
        next_steps = []
        
        if strength_score >= 70:
            next_steps.append({
                "step": 1,
                "action": "Complete Form CH-100",
                "details": "Download and complete California Civil Harassment Restraining Order form from courts.ca.gov",
                "timeline": "Today"
            })
            next_steps.append({
                "step": 2,
                "action": "File with Court",
                "details": "File the completed form at your local superior court. Bring all evidence and documentation.",
                "timeline": "Within 1 week"
            })
            next_steps.append({
                "step": 3,
                "action": "Prepare for Hearing",
                "details": "If temporary order is granted, prepare for the hearing. Organize all evidence and witness statements.",
                "timeline": "2-3 weeks after filing"
            })
        elif strength_score >= 50:
            next_steps.append({
                "step": 1,
                "action": "Strengthen Evidence",
                "details": "Document additional incidents, file police report, gather witness statements",
                "timeline": "1-2 weeks"
            })
            next_steps.append({
                "step": 2,
                "action": "Re-assess Case",
                "details": "Use this tool again after gathering more evidence",
                "timeline": "After step 1"
            })
            next_steps.append({
                "step": 3,
                "action": "File if Score Improves",
                "details": "If your score improves to 70+, proceed with filing",
                "timeline": "After re-assessment"
            })
        else:
            next_steps.append({
                "step": 1,
                "action": "Document Everything",
                "details": "Start keeping a detailed log of all incidents with dates, times, and descriptions",
                "timeline": "Starting today"
            })
            next_steps.append({
                "step": 2,
                "action": "File Police Report",
                "details": "File a police report for recent incidents if you feel safe doing so",
                "timeline": "Within 1 week"
            })
            next_steps.append({
                "step": 3,
                "action": "Wait for Additional Incidents",
                "details": "If harassment continues, document 2+ incidents before filing",
                "timeline": "1-4 weeks"
            })
            next_steps.append({
                "step": 4,
                "action": "Consult Legal Aid",
                "details": "Contact free legal aid organizations for guidance",
                "timeline": "Before filing"
            })
        
        return next_steps
    
    def _generate_case_summary(
        self, case: CaseInput, strength_score: float, overall_assessment: str,
        requirement_assessments: List[Dict]
    ) -> str:
        """Generate case summary"""
        met_requirements = sum(1 for req in requirement_assessments if req["met"] and req["requirement"]["required"])
        total_required = sum(1 for req in requirement_assessments if req["requirement"]["required"])
        
        summary = f"Based on California Code of Civil Procedure §527.6, your case has been assessed as {overall_assessment} "
        summary += f"with a strength score of {strength_score:.1f}/100. "
        
        summary += f"You have {case.num_incidents} documented incident(s), "
        if case.most_recent_incident_days_ago <= 30:
            summary += f"with the most recent occurring {case.most_recent_incident_days_ago} day(s) ago. "
        else:
            summary += f"with the most recent occurring {case.most_recent_incident_days_ago} day(s) ago. "
        
        summary += f"Of the {total_required} required legal requirements, {met_requirements} are met. "
        
        if case.has_police_report:
            summary += "You have filed a police report, which strengthens your case. "
        
        if case.has_witnesses:
            summary += f"You have {case.num_witnesses} witness(es) who can corroborate your account. "
        
        if strength_score >= 70:
            summary += "Your case appears to meet the legal requirements for a civil harassment restraining order. "
        elif strength_score >= 50:
            summary += "Your case has moderate strength but may benefit from additional evidence before filing. "
        else:
            summary += "Your case currently has weak strength and should be strengthened with additional evidence before filing. "
        
        summary += "This assessment is based on general legal requirements and cannot predict your specific case outcome. "
        summary += "For legal advice specific to your situation, consult with a licensed California attorney."
        
        return summary

