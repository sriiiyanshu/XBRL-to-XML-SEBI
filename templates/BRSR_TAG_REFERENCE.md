# BRSR XBRL Tag Reference - Complete Developer Guide

> **Version:** SEBI BRSR Taxonomy 2025-05-31  
> **Total Tags:** 1073  
> **Purpose:** Complete reference for form-filling application developers

---

## Quick Reference

| Section | Tag Count | Description |
|---------|-----------|-------------|
| Section A | 542 | General Disclosures |
| Section B | 33 | Management and Process Disclosures |
| Principle 1 | 77 | Ethics, Transparency and Accountability |
| Principle 2 | 39 | Product Lifecycle Sustainability |
| Principle 3 | 71 | Employee Wellbeing |
| Principle 4 | 13 | Stakeholder Engagement |
| Principle 5 | 48 | Human Rights |
| Principle 6 | 168 | Environmental |
| Principle 7 | 12 | Public Policy |
| Principle 8 | 43 | Inclusive Growth |
| Principle 9 | 27 | Customer Value |
| **TOTAL** | **1073** | |

---

## Data Type Reference

| XBRL Type | JSON Type | Example | Description |
|-----------|-----------|---------|-------------|
| `stringItemType` | string | "ABC Limited" | Text values |
| `dateItemType` | string | "2024-03-31" | ISO date format (YYYY-MM-DD) |
| `booleanItemType` | boolean | true/false | Yes/No fields |
| `decimalItemType` | number | 123.45 | Decimal numbers |
| `integerItemType` | number | 100 | Whole numbers |
| `monetaryItemType` | number | 1000000.00 | Currency values (requires unit: INR) |
| `percentItemType` | number | 25.5 | Percentage values (not "25.5%") |
| `textBlockItemType` | string | "<p>...</p>" | HTML/Rich text content |

---

## Period Types

| Period Type | When to Use | Context Example |
|-------------|-------------|-----------------|
| `duration` | Values that span a period | FY 2023-24 (Apr 1, 2023 - Mar 31, 2024) |
| `instant` | Point-in-time values | Balance as on Mar 31, 2024 |

---

## API Input Format

For each tag, send data in this format:

```json
{
  "tag": "TagName",
  "value": "your_value",
  "period": "duration" or "instant",
  "unit": "INR" (only for monetary/numeric),
  "decimals": "0" (for numeric precision)
}
```

---

## Section A: General Disclosures

**Tag Count:** 542

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `CorporateIdentityNumber` | duration |
| 2 | `NameOfTheCompany` | duration |
| 3 | `DateOfIncorporation` | duration |
| 4 | `AddressOfRegisteredOfficeOfCompany` | duration |
| 5 | `AddressOfCorporateOfficeOfCompany` | duration |
| 6 | `EMailOfTheCompany` | duration |
| 7 | `TelephoneOfCompany` | duration |
| 8 | `WebsiteOfCompany` | duration |
| 9 | `DateOfStartOfFinancialYear` | duration |
| 10 | `DateOfEndOfFinancialYear` | duration |
| 11 | `DateOfStartOfPreviousYear` | duration |
| 12 | `DateOfEndOfPreviousYear` | duration |
| 13 | `DateOfStartOfPriorToPreviousYear` | duration |
| 14 | `DateOfEndOfPriorToPreviousYear` | duration |
| 15 | `NameOfStockExchangeWhereTheCompanyIsListed` | duration |
| 16 | `DescriptionOfOtherStockExchangeWhereTheCompanyIsListed` | duration |
| 17 | `CountryOfOtherStockExchange` | duration |
| 18 | `ValueOfSharesPaidUp` | duration |
| 19 | `NameOfContactPerson` | duration |
| 20 | `ContactNumberOfContactPerson` | duration |
| 21 | `EMailOfContactPerson` | duration |
| 22 | `ReportingBoundary` | duration |
| 23 | `WhetherTheCompanyHasUndertakenAssessmentOrAssuranceOfTheBRSRCore` | duration |
| 24 | `NameOfTheCompanyOrLLPOrFirmOfAssessmentOrAssuranceProvider` | duration |
| 25 | `CompanyIDOrLLPIDOrFirmIDOfAssessmentOrAssuranceProvider` | duration |
| 26 | `NameOfTheAssessorOrAssurer` | duration |
| 27 | `DesignationOfAssessorOrAssurer` | duration |
| 28 | `DateOfSigningByAssessorOrAssurer` | duration |
| 29 | `TypeOfAssessmentOrAssuranceObtain` | duration |
| 30 | `TypeOfAssuranceForSectionAGeneralDisclosures` | duration |
| 31 | `TypeOfAssuranceForDetailsOfTheListedEntity` | duration |
| 32 | `WhetherCorporateIdentityNumberIsAssuredByAssurer` | duration |
| 33 | `AssuranceSubTypeForCorporateIdentityNumber` | duration |
| 34 | `RemarksForAssuranceOfCorporateIdentityNumber` | duration |
| 35 | `WhetherNameOfTheCompanyIsAssuredByAssurer` | duration |
| 36 | `AssuranceSubTypeForNameOfTheCompany` | duration |
| 37 | `RemarksForAssuranceOfNameOfTheCompany` | duration |
| 38 | `WhetherYearOfIncorporationIsAssuredByAssurer` | duration |
| 39 | `AssuranceSubTypeForYearOfIncorporation` | duration |
| 40 | `RemarksForAssuranceOfYearOfIncorporation` | duration |
| 41 | `WhetherAddressOfRegisteredOfficeOfCompanyIsAssuredByAssurer` | duration |
| 42 | `AssuranceSubTypeForAddressOfRegisteredOfficeOfCompany` | duration |
| 43 | `RemarksForAssuranceOfAddressOfRegisteredOfficeOfCompany` | duration |
| 44 | `WhetherAddressOfCorporateOfficeOfCompanyIsAssuredByAssurer` | duration |
| 45 | `AssuranceSubTypeForAddressOfCorporateOfficeOfCompany` | duration |
| 46 | `RemarksForAssuranceOfAddressOfCorporateOfficeOfCompany` | duration |
| 47 | `WhetherEMailOfTheCompanyIsAssuredByAssurer` | duration |
| 48 | `AssuranceSubTypeForEMailOfTheCompany` | duration |
| 49 | `RemarksForAssuranceOfEMailOfTheCompany` | duration |
| 50 | `WhetherTelephoneOfCompanyIsAssuredByAssurer` | duration |
| 51 | `AssuranceSubTypeForTelephoneOfCompany` | duration |
| 52 | `RemarksForAssuranceOfTelephoneOfCompany` | duration |
| 53 | `WhetherWebsiteOfCompanyIsAssuredByAssurer` | duration |
| 54 | `AssuranceSubTypeForWebsiteOfCompany` | duration |
| 55 | `RemarksForAssuranceOfWebsiteOfCompany` | duration |
| 56 | `WhetherDetailsOfFinancialYearForWhichReportingIsBeingDoneIsAssuredByAssurer` | duration |
| 57 | `AssuranceSubTypeForDetailsOfFinancialYearForWhichReportingIsBeingDone` | duration |
| 58 | `RemarksForAssuranceOfDetailsOfFinancialYearForWhichReportingIsBeingDone` | duration |
| 59 | `WhetherDetailsOfTheStockExchangeWhereTheCompanyIsListedIsAssuredByAssurer` | duration |
| 60 | `AssuranceSubTypeForDetailsOfTheStockExchangeWhereTheCompanyIsListed` | duration |
| 61 | `RemarksForAssuranceOfDetailsOfTheStockExchangeWhereTheCompanyIsListed` | duration |
| 62 | `WhetherValueOfSharesPaidUpIsAssuredByAssurer` | duration |
| 63 | `AssuranceSubTypeForValueOfSharesPaidUp` | duration |
| 64 | `RemarksForAssuranceOfValueOfSharesPaidUp` | duration |
| 65 | `WhetherNameAndContactDetailsOfTheContactPersonInCaseOfAnyQueriesOnTheBRSRReportIsAssuredByAssurer` | duration |
| 66 | `AssuranceSubTypeForNameAndContactDetailsOfTheContactPersonInCaseOfAnyQueriesOnTheBRSRReport` | duration |
| 67 | `RemarksForAssuranceOfNameAndContactDetailsOfTheContactPersonInCaseOfAnyQueriesOnTheBRSRReport` | duration |
| 68 | `WhetherReportingBoundaryIsAssuredByAssurer` | duration |
| 69 | `AssuranceSubTypeForReportingBoundary` | duration |
| 70 | `RemarksForAssuranceOfReportingBoundary` | duration |
| 71 | `TypeOfAssuranceForDetailsOfProductsOrServices` | duration |
| 72 | `WhetherDetailsOfBusinessActivitiesAccountingForNinetyPercentOfTheTurnoverIsAssuredByAssurer` | duration |
| 73 | `AssuranceSubTypeForDetailsOfBusinessActivitiesAccountingForNinetyPercentOfTheTurnover` | duration |
| 74 | `RemarksForAssuranceOfDetailsOfBusinessActivitiesAccountingForNinetyPercentOfTheTurnover` | duration |
| 75 | `WhetherProductsOrServicesSoldByTheEntityAccountingForNinetyPercentOfTheTurnoverIsAssuredByAssurer` | duration |
| 76 | `AssuranceSubTypeForProductsOrServicesSoldByTheEntityAccountingForNinetyPercentOfTheTurnover` | duration |
| 77 | `RemarksForAssuranceOfProductsOrServicesSoldByTheEntityAccountingForNinetyPercentOfTheTurnover` | duration |
| 78 | `TypeOfAssuranceForDetailsOfOperations` | duration |
| 79 | `WhetherDetailsOfNumberOfLocationsWherePlantsAndOrOperationsOrOfficesOfTheEntityAreSituatedIsAssuredByAssurer` | duration |
| 80 | `AssuranceSubTypeForDetailsOfNumberOfLocationsWherePlantsAndOrOperationsOrOfficesOfTheEntityAreSituated` | duration |
| 81 | `RemarksForAssuranceOfDetailsOfNumberOfLocationsWherePlantsAndOrOperationsOrOfficesOfTheEntityAreSituated` | duration |
| 82 | `WhetherMarketsServedByTheEntityIsAssuredByAssurer` | duration |
| 83 | `AssuranceSubTypeForMarketsServedByTheEntity` | duration |
| 84 | `RemarksForAssuranceOfMarketsServedByTheEntity` | duration |
| 85 | `TypeOfAssuranceForDetailsOfEmployees` | duration |
| 86 | `WhetherDetailsOfEmployeesAsAtTheEndOfFinancialYearIsAssuredByAssurer` | duration |
| 87 | `AssuranceSubTypeForDetailsOfEmployeesAsAtTheEndOfFinancialYear` | duration |
| 88 | `RemarksForAssuranceOfDetailsOfEmployeesAsAtTheEndOfFinancialYear` | duration |
| 89 | `WhetherParticipationOrInclusionOrRepresentationOfWomenIsAssuredByAssurer` | duration |
| 90 | `AssuranceSubTypeForParticipationOrInclusionOrRepresentationOfWomen` | duration |
| 91 | `RemarksForAssuranceOfParticipationOrInclusionOrRepresentationOfWomen` | duration |
| 92 | `WhetherTurnoverRateForPermanentEmployeesAndWorkersDiscloseTrendsForPastThreeYearsIsAssuredByAssurer` | duration |
| 93 | `AssuranceSubTypeForTurnoverRateForPermanentEmployeesAndWorkersDiscloseTrendsForPastThreeYears` | duration |
| 94 | `RemarksForAssuranceOfTurnoverRateForPermanentEmployeesAndWorkersDiscloseTrendsForPastThreeYears` | duration |
| 95 | `TypeOfAssuranceForDetailsOfHoldingSubsidiaryAndAssociateCompaniesIncludingJointVentures` | duration |
| 96 | `WhetherNamesOfHoldingSubsidiaryAssociateCompaniesJointVenturesIsAssuredByAssurer` | duration |
| 97 | `AssuranceSubTypeForNamesOfHoldingSubsidiaryAssociateCompaniesJointVentures` | duration |
| 98 | `RemarksForAssuranceOfNamesOfHoldingSubsidiaryAssociateCompaniesJointVentures` | duration |
| 99 | `TypeOfAssuranceForDetailsOfCSR` | duration |
| 100 | `WhetherCSRIsApplicableAsPerSection135OfCompaniesAct2013IsAssuredByAssurer` | duration |
| 101 | `AssuranceSubTypeForWhetherCSRIsApplicableAsPerSection135OfCompaniesAct2013` | duration |
| 102 | `RemarksForAssuranceOfWhetherCSRIsApplicableAsPerSection135OfCompaniesAct2013` | duration |
| 103 | `TypeOfAssuranceForTransparencyAndDisclosuresCompliances` | duration |
| 104 | `WhetherComplaintsOrGrievancesOnAnyOfThePrinciplesUnderTheNationalGuidelinesOnResponsibleBusinessConductIsAssuredByAssurer` | duration |
| 105 | `AssuranceSubTypeForComplaintsOrGrievancesOnAnyOfThePrinciplesUnderTheNationalGuidelinesOnResponsibleBusinessConduct` | duration |
| 106 | `RemarksForAssuranceOfComplaintsOrGrievancesOnAnyOfThePrinciplesUnderTheNationalGuidelinesOnResponsibleBusinessConduct` | duration |
| 107 | `WhetherOverviewOfTheEntitysMaterialResponsibleBusinessConductIssuesIsAssuredByAssurer` | duration |
| 108 | `AssuranceSubTypeForOverviewOfTheEntitysMaterialResponsibleBusinessConductIssues` | duration |
| 109 | `RemarksForAssuranceOfOverviewOfTheEntitysMaterialResponsibleBusinessConductIssues` | duration |
| 110 | `TypeOfAssuranceForSectionBManagementAndProcessDisclosures` | duration |
| 111 | `TypeOfAssuranceForPolicyAndManagementProcesses` | duration |
| 112 | `AssurerHasAssuredWhetherYourEntitysPolicyOrPoliciesCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 113 | `AssuranceSubTypeForWhetherYourEntitysPolicyOrPoliciesCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 114 | `RemarksForAssuranceOfWhetherYourEntitysPolicyOrPoliciesCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 115 | `AssurerHasAssuredWhetherTheEntityHasTranslatedThePolicyIntoProcedures` | duration |
| 116 | `AssuranceSubTypeForWhetherTheEntityHasTranslatedThePolicyIntoProcedures` | duration |
| 117 | `RemarksForAssuranceOfWhetherTheEntityHasTranslatedThePolicyIntoProcedures` | duration |
| 118 | `AssurerHasAssuredWhetherTheEnlistedPoliciesExtendToYourValueChainPartners` | duration |
| 119 | `AssuranceSubTypeForWhetherTheEnlistedPoliciesExtendToYourValueChainPartners` | duration |
| 120 | `RemarksForAssuranceOfWhetherTheEnlistedPoliciesExtendToYourValueChainPartners` | duration |
| 121 | `WhetherNameOfTheNationalAndInternationalCodesOrCertificationsOrLabelsOrStandardsAdoptedByYourEntityAndMappedToEachPrincipleIsAssuredByAssurer` | duration |
| 122 | `AssuranceSubTypeForNameOfTheNationalAndInternationalCodesOrCertificationsOrLabelsOrStandardsAdoptedByYourEntityAndMappedToEachPrinciple` | duration |
| 123 | `RemarksForAssuranceOfNameOfTheNationalAndInternationalCodesOrCertificationsOrLabelsOrStandardsAdoptedByYourEntityAndMappedToEachPrinciple` | duration |
| 124 | `WhetherSpecificCommitmentsGoalsAndTargetsSetByTheEntityWithDefinedTimelinesIsAssuredByAssurer` | duration |
| 125 | `AssuranceSubTypeForSpecificCommitmentsGoalsAndTargetsSetByTheEntityWithDefinedTimelines` | duration |
| 126 | `RemarksForAssuranceOfSpecificCommitmentsGoalsAndTargetsSetByTheEntityWithDefinedTimelines` | duration |
| 127 | `WhetherPerformanceOfTheEntityAgainstTheSpecificCommitmentsGoalsAndTargetsAlongWithReasonsInCaseTheSameAreNotMetIsAssuredByAssurer` | duration |
| 128 | `AssuranceSubTypeForPerformanceOfTheEntityAgainstTheSpecificCommitmentsGoalsAndTargetsAlongWithReasonsInCaseTheSameAreNotMet` | duration |
| 129 | `RemarksForAssuranceOfPerformanceOfTheEntityAgainstTheSpecificCommitmentsGoalsAndTargetsAlongWithReasonsInCaseTheSameAreNotMet` | duration |
| 130 | `TypeOfAssuranceForGovernanceLeadershipAndOversight` | duration |
| 131 | `WhetherStatementByDirectorResponsibleForTheBusinessResponsibilityReportHighlightingESGRelatedChallengesTargetsAndAchievementsIsAssuredByAssurer` | duration |
| 132 | `AssuranceSubTypeForStatementByDirectorResponsibleForTheBusinessResponsibilityReportHighlightingESGRelatedChallengesTargetsAndAchievements` | duration |
| 133 | `RemarksForAssuranceOfStatementByDirectorResponsibleForTheBusinessResponsibilityReportHighlightingESGRelatedChallengesTargetsAndAchievements` | duration |
| 134 | `WhetherDetailsOfTheHighestAuthorityResponsibleForImplementationAndOversightOfTheBusinessResponsibilityPolicyIsAssuredByAssurer` | duration |
| 135 | `AssuranceSubTypeForDetailsOfTheHighestAuthorityResponsibleForImplementationAndOversightOfTheBusinessResponsibilityPolicy` | duration |
| 136 | `RemarksForAssuranceOfDetailsOfTheHighestAuthorityResponsibleForImplementationAndOversightOfTheBusinessResponsibilityPolicy` | duration |
| 137 | `AssurerHasAssuredWhetherTheEntityHaveASpecifiedCommitteeOfTheBoardOrDirectorResponsibleForDecisionMakingOnSustainabilityRelatedIssues` | duration |
| 138 | `AssuranceSubTypeForWhetherTheEntityHaveASpecifiedCommitteeOfTheBoardOrDirectorResponsibleForDecisionMakingOnSustainabilityRelatedIssues` | duration |
| 139 | `RemarksForAssuranceOfWhetherTheEntityHaveASpecifiedCommitteeOfTheBoardOrDirectorResponsibleForDecisionMakingOnSustainabilityRelatedIssues` | duration |
| 140 | `WhetherPerformanceAgainstAbovePoliciesAndFollowUpActionIsAssuredByAssurer` | duration |
| 141 | `AssuranceSubTypeForPerformanceAgainstAbovePoliciesAndFollowUpAction` | duration |
| 142 | `RemarksForAssuranceOfPerformanceAgainstAbovePoliciesAndFollowUpAction` | duration |
| 143 | `WhetherComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliancesIsAssuredByAssurer` | duration |
| 144 | `AssuranceSubTypeForComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliances` | duration |
| 145 | `RemarksForAssuranceOfComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliances` | duration |
| 146 | `AssurerHasAssuredWhetherTheEntityHasCarriedOutIndependentAssessmentEvaluationOfTheWorkingOfItsPoliciesByAnExternalAgency` | duration |
| 147 | `AssuranceSubTypeForWhetherTheEntityHasCarriedOutIndependentAssessmentEvaluationOfTheWorkingOfItsPoliciesByAnExternalAgency` | duration |
| 148 | `RemarksForAssuranceOfWhetherTheEntityHasCarriedOutIndependentAssessmentEvaluationOfTheWorkingOfItsPoliciesByAnExternalAgency` | duration |
| 149 | `WhetherReasonsIfPoliciesNotCoverEachPrincipleAndItsCoreElementsOfTheNGRBCsIsAssuredByAssurer` | duration |
| 150 | `AssuranceSubTypeForReasonsIfPoliciesNotCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 151 | `RemarksForAssuranceOfReasonsIfPoliciesNotCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 152 | `TypeOfAssuranceForSectionCPrincipleWisePerformanceDisclosures` | duration |
| 153 | `TypeOfAssuranceForPrinciple1EssentialIndicators` | duration |
| 154 | `WhetherPercentageCoverageByTrainingAndAwarenessProgramsOnAnyOfThePrinciplesDuringTheFinancialYearForBODOrKMPOrEmployeeOrWorkerIsAssuredByAssurer` | duration |
| 155 | `AssuranceSubTypeForPercentageCoverageByTrainingAndAwarenessProgramsOnAnyOfThePrinciplesDuringTheFinancialYearForBODOrKMPOrEmployeeOrWorker` | duration |
| 156 | `RemarksForAssuranceOfPercentageCoverageByTrainingAndAwarenessProgramsOnAnyOfThePrinciplesDuringTheFinancialYearForBODOrKMPOrEmployeeOrWorker` | duration |
| 157 | `WhetherDetailsOfFinesOrPenaltiesOrPunishmentOrAwardOrCompoundingFeesOrSettlementIsAssuredByAssurer` | duration |
| 158 | `AssuranceSubTypeForDetailsOfFinesOrPenaltiesOrPunishmentOrAwardOrCompoundingFeesOrSettlement` | duration |
| 159 | `RemarksForAssuranceOfDetailsOfFinesOrPenaltiesOrPunishmentOrAwardOrCompoundingFeesOrSettlement` | duration |
| 160 | `WhetherDetailsOfTheAppealOrRevisionPreferredInCasesWhereMonetaryOrNonMonetaryActionHasBeenAppealedIsAssuredByAssurer` | duration |
| 161 | `AssuranceSubTypeForDetailsOfTheAppealOrRevisionPreferredInCasesWhereMonetaryOrNonMonetaryActionHasBeenAppealed` | duration |
| 162 | `RemarksForAssuranceOfDetailsOfTheAppealOrRevisionPreferredInCasesWhereMonetaryOrNonMonetaryActionHasBeenAppealed` | duration |
| 163 | `WhetherDetailsAndWeblinkOfAnAntiCorruptionOrAntiBriberyPolicyIsPlaceIsAssuredByAssurer` | duration |
| 164 | `AssuranceSubTypeForDetailsAndWeblinkOfAnAntiCorruptionOrAntiBriberyPolicyIsPlace` | duration |
| 165 | `RemarksForAssuranceOfDetailsAndWeblinkOfAnAntiCorruptionOrAntiBriberyPolicyIsPlace` | duration |
| 166 | `WhetherNumberOfDirectorsOrKMPsOrEmployeesOrWorkersAgainstWhomDisciplinaryActionWasTakenByAnyLawEnforcementAgencyForTheChargesOfBriberyOrCorruptionIsAssuredByAssurer` | duration |
| 167 | `AssuranceSubTypeForNumberOfDirectorsOrKMPsOrEmployeesOrWorkersAgainstWhomDisciplinaryActionWasTakenByAnyLawEnforcementAgencyForTheChargesOfBriberyOrCorruption` | duration |
| 168 | `RemarksForAssuranceOfNumberOfDirectorsOrKMPsOrEmployeesOrWorkersAgainstWhomDisciplinaryActionWasTakenByAnyLawEnforcementAgencyForTheChargesOfBriberyOrCorruption` | duration |
| 169 | `WhetherDetailsOfComplaintsWithRegardToConflictOfInterestIsAssuredByAssurer` | duration |
| 170 | `AssuranceSubTypeForDetailsOfComplaintsWithRegardToConflictOfInterest` | duration |
| 171 | `RemarksForAssuranceOfDetailsOfComplaintsWithRegardToConflictOfInterest` | duration |
| 172 | `WhetherDetailsOfAnyCorrectiveActionTakenOrUnderwayOnIssuesRelatedToFinesOrPenaltiesOrActionTakenByRegulatorsOrLawEnforcementAgenciesOrJudicialInstitutionsOnCasesOfCorruptionAndConflictsOfInterestIsAssuredByAssurer` | duration |
| 173 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionTakenOrUnderwayOnIssuesRelatedToFinesOrPenaltiesOrActionTakenByRegulatorsOrLawEnforcementAgenciesOrJudicialInstitutionsOnCasesOfCorruptionAndConflictsOfInterest` | duration |
| 174 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionTakenOrUnderwayOnIssuesRelatedToFinesOrPenaltiesOrActionTakenByRegulatorsOrLawEnforcementAgenciesOrJudicialInstitutionsOnCasesOfCorruptionAndConflictsOfInterest` | duration |
| 175 | `WhetherNumberOfDaysOfAccountsPayablesIsAssuredByAssurer` | duration |
| 176 | `AssuranceSubTypeForNumberOfDaysOfAccountsPayables` | duration |
| 177 | `RemarksForAssuranceOfNumberOfDaysOfAccountsPayables` | duration |
| 178 | `WhetherDetailsOfConcentrationOfPurchasesAndSalesWithTradingHousesDealersAndRelatedPartiesAlongWithLoansAndAdvancesAndInvestmentsWithRelatedPartiesIsAssuredByAssurer` | duration |
| 179 | `AssuranceSubTypeForDetailsOfConcentrationOfPurchasesAndSalesWithTradingHousesDealersAndRelatedPartiesAlongWithLoansAndAdvancesAndInvestmentsWithRelatedParties` | duration |
| 180 | `RemarksForAssuranceOfDetailsOfConcentrationOfPurchasesAndSalesWithTradingHousesDealersAndRelatedPartiesAlongWithLoansAndAdvancesAndInvestmentsWithRelatedParties` | duration |
| 181 | `TypeOfAssuranceForPrinciple1LeadershipIndicators` | duration |
| 182 | `WhetherAwarenessProgrammesConductedForValueChainPartnersOnAnyOfThePrinciplesDuringTheFinancialYearIsAssuredByAssurer` | duration |
| 183 | `AssuranceSubTypeForAwarenessProgrammesConductedForValueChainPartnersOnAnyOfThePrinciplesDuringTheFinancialYear` | duration |
| 184 | `RemarksForAssuranceOfAwarenessProgrammesConductedForValueChainPartnersOnAnyOfThePrinciplesDuringTheFinancialYear` | duration |
| 185 | `WhetherTheEntityHaveProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoardIsAssuredByAssurer` | duration |
| 186 | `AssuranceSubTypeForTheEntityHaveProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoard` | duration |
| 187 | `RemarksForAssuranceOfTheEntityHaveProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoard` | duration |
| 188 | `TypeOfAssuranceForPrinciple2EssentialIndicators` | duration |
| 189 | `WhetherPercentageOfRAndDAndCapitalExpenditureInvestmentsInSpecificTechnologiesIsAssuredByAssurer` | duration |
| 190 | `AssuranceSubTypeForPercentageOfRAndDAndCapitalExpenditureInvestmentsInSpecificTechnologies` | duration |
| 191 | `RemarksForAssuranceOfPercentageOfRAndDAndCapitalExpenditureInvestmentsInSpecificTechnologies` | duration |
| 192 | `WhetherTheEntityHaveProceduresInPlaceForSustainableSourcingAndPercentageOfInputsWereSourcedSustainablyIsAssuredByAssurer` | duration |
| 193 | `AssuranceSubTypeForTheEntityHaveProceduresInPlaceForSustainableSourcingAndPercentageOfInputsWereSourcedSustainably` | duration |
| 194 | `RemarksForAssuranceOfTheEntityHaveProceduresInPlaceForSustainableSourcingAndPercentageOfInputsWereSourcedSustainably` | duration |
| 195 | `WhetherDescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForPlasticsIncludingPackagingEWasteHazardousWasteAndOtherWasteIsAssuredByAssurer` | duration |
| 196 | `AssuranceSubTypeForDescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForPlasticsIncludingPackagingEWasteHazardousWasteAndOtherWaste` | duration |
| 197 | `RemarksForAssuranceOfDescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForPlasticsIncludingPackagingEWasteHazardousWasteAndOtherWaste` | duration |
| 198 | `AssurerHasAssuredWhetherTheWasteCollectionPlanIsInLineWithTheExtendedProducerResponsibilityPlanSubmittedToPollutionControlBoardsAndStepsTakenToAddressTheWasteCollectionPlanIfNotSubmitted` | duration |
| 199 | `AssuranceSubTypeForWhetherTheWasteCollectionPlanIsInLineWithTheExtendedProducerResponsibilityPlanSubmittedToPollutionControlBoardsAndStepsTakenToAddressTheWasteCollectionPlanIfNotSubmitted` | duration |
| 200 | `RemarksForAssuranceOfWhetherTheWasteCollectionPlanIsInLineWithTheExtendedProducerResponsibilityPlanSubmittedToPollutionControlBoardsAndStepsTakenToAddressTheWasteCollectionPlanIfNotSubmitted` | duration |
| 201 | `TypeOfAssuranceForPrinciple2LeadershipIndicators` | duration |
| 202 | `AssurerHasAssuredWhetherTheEntityConductedLifeCyclePerspectiveOrAssessmentsForAnyOfItsProductsOrForItsServices` | duration |
| 203 | `AssuranceSubTypeForWhetherTheEntityConductedLifeCyclePerspectiveOrAssessmentsForAnyOfItsProductsOrForItsServices` | duration |
| 204 | `RemarksForAssuranceOfWhetherTheEntityConductedLifeCyclePerspectiveOrAssessmentsForAnyOfItsProductsOrForItsServices` | duration |
| 205 | `WhetherDetailsOfSignificantSocialOrEnvironmentalConcernsFromProductionOrDisposalOfProductOrServiceWithActionTakenToMitigateTheSameIsAssuredByAssurer` | duration |
| 206 | `AssuranceSubTypeForDetailsOfSignificantSocialOrEnvironmentalConcernsFromProductionOrDisposalOfProductOrServiceWithActionTakenToMitigateTheSame` | duration |
| 207 | `RemarksForAssuranceOfDetailsOfSignificantSocialOrEnvironmentalConcernsFromProductionOrDisposalOfProductOrServiceWithActionTakenToMitigateTheSame` | duration |
| 208 | `WhetherDetailsOfPercentageOfRecycledOrReusedInputMaterialToTotalMaterialByValueUsedInProductionOrProvidingServicesIsAssuredByAssurer` | instant |
| 209 | `AssuranceSubTypeForDetailsOfPercentageOfRecycledOrReusedInputMaterialToTotalMaterialByValueUsedInProductionOrProvidingServices` | instant |
| 210 | `RemarksForAssuranceOfDetailsOfPercentageOfRecycledOrReusedInputMaterialToTotalMaterialByValueUsedInProductionOrProvidingServices` | instant |
| 211 | `WhetherTheProductsAndPackagingReclaimedAtEndOfLifeOfProductsAmountReusedOrRecycledOrSafelyDisposedIsAssuredByAssurer` | instant |
| 212 | `AssuranceSubTypeForTheProductsAndPackagingReclaimedAtEndOfLifeOfProductsAmountReusedOrRecycledOrSafelyDisposed` | instant |
| 213 | `RemarksForAssuranceOfTheProductsAndPackagingReclaimedAtEndOfLifeOfProductsAmountReusedOrRecycledOrSafelyDisposed` | instant |
| 214 | `WhetherDetailsOfReclaimedProductsAndTheirPackagingMaterialsForEachProductCategoryIsAssuredByAssurer` | duration |
| 215 | `AssuranceSubTypeForDetailsOfReclaimedProductsAndTheirPackagingMaterialsForEachProductCategory` | duration |
| 216 | `RemarksForAssuranceOfDetailsOfReclaimedProductsAndTheirPackagingMaterialsForEachProductCategory` | duration |
| 217 | `TypeOfAssuranceForPrinciple3EssentialIndicators` | duration |
| 218 | `WhetherDetailsOfMeasuresForTheWellBeingOfEmployeesAndWorkersAndSpendingOnItIsAssuredByAssurer` | duration |
| 219 | `AssuranceSubTypeForDetailsOfMeasuresForTheWellBeingOfEmployeesAndWorkersAndSpendingOnIt` | duration |
| 220 | `RemarksForAssuranceOfDetailsOfMeasuresForTheWellBeingOfEmployeesAndWorkersAndSpendingOnIt` | duration |
| 221 | `WhetherDetailsOfRetirementBenefitsIsAssuredByAssurer` | duration |
| 222 | `AssuranceSubTypeForDetailsOfRetirementBenefits` | duration |
| 223 | `RemarksForAssuranceOfDetailsOfRetirementBenefits` | duration |
| 224 | `WhetherThePremisesOrOfficesOfTheEntityAccessibleToDifferentlyAbledEmployeesAndWorkersAndStepsAreBeingTakenByTheEntityIfThePremisesOrOfficesOfTheEntityNotAccessibleIsAssuredByAssurer` | duration |
| 225 | `AssuranceSubTypeForThePremisesOrOfficesOfTheEntityAccessibleToDifferentlyAbledEmployeesAndWorkersAndStepsAreBeingTakenByTheEntityIfThePremisesOrOfficesOfTheEntityNotAccessible` | duration |
| 226 | `RemarksForAssuranceOfThePremisesOrOfficesOfTheEntityAccessibleToDifferentlyAbledEmployeesAndWorkersAndStepsAreBeingTakenByTheEntityIfThePremisesOrOfficesOfTheEntityNotAccessible` | duration |
| 227 | `AssurerHasAssuredWhetherTheEntityHaveAnEqualOpportunityPolicyAsPerTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 228 | `AssuranceSubTypeForWhetherTheEntityHaveAnEqualOpportunityPolicyAsPerTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 229 | `RemarksForAssuranceOfWhetherTheEntityHaveAnEqualOpportunityPolicyAsPerTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 230 | `WhetherReturnToWorkAndRetentionRatesOfPermanentEmployeesAndWorkersThatTookParentalLeaveIsAssuredByAssurer` | duration |
| 231 | `AssuranceSubTypeForReturnToWorkAndRetentionRatesOfPermanentEmployeesAndWorkersThatTookParentalLeave` | duration |
| 232 | `RemarksForAssuranceOfReturnToWorkAndRetentionRatesOfPermanentEmployeesAndWorkersThatTookParentalLeave` | duration |
| 233 | `AssurerHasAssuredWhetherIsThereAMechanismAvailableToReceiveAndRedressGrievancesForTheFollowingCategoriesOfEmployeesAndWorker` | duration |
| 234 | `AssuranceSubTypeForWhetherIsThereAMechanismAvailableToReceiveAndRedressGrievancesForTheFollowingCategoriesOfEmployeesAndWorker` | duration |
| 235 | `RemarksForAssuranceOfWhetherIsThereAMechanismAvailableToReceiveAndRedressGrievancesForTheFollowingCategoriesOfEmployeesAndWorker` | duration |
| 236 | `WhetherMembershipOfEmployeesAndWorkerInAssociationsOrUnionsRecognisedByTheListedEntityIsAssuredByAssurer` | duration |
| 237 | `AssuranceSubTypeForMembershipOfEmployeesAndWorkerInAssociationsOrUnionsRecognisedByTheListedEntity` | duration |
| 238 | `RemarksForAssuranceOfMembershipOfEmployeesAndWorkerInAssociationsOrUnionsRecognisedByTheListedEntity` | duration |
| 239 | `WhetherDetailsOfTrainingGivenToEmployeesAndWorkersIsAssuredByAssurer` | duration |
| 240 | `AssuranceSubTypeForDetailsOfTrainingGivenToEmployeesAndWorkers` | duration |
| 241 | `RemarksForAssuranceOfDetailsOfTrainingGivenToEmployeesAndWorkers` | duration |
| 242 | `WhetherDetailsOfPerformanceAndCareerDevelopmentReviewsOfEmployeesAndWorkerIsAssuredByAssurer` | duration |
| 243 | `AssuranceSubTypeForDetailsOfPerformanceAndCareerDevelopmentReviewsOfEmployeesAndWorker` | duration |
| 244 | `RemarksForAssuranceOfDetailsOfPerformanceAndCareerDevelopmentReviewsOfEmployeesAndWorker` | duration |
| 245 | `WhetherHealthAndSafetyManagementSystemIsAssuredByAssurer` | duration |
| 246 | `AssuranceSubTypeForHealthAndSafetyManagementSystem` | duration |
| 247 | `RemarksForAssuranceOfHealthAndSafetyManagementSystem` | duration |
| 248 | `WhetherDetailsOfSafetyRelatedIncidentsIsAssuredByAssurer` | duration |
| 249 | `AssuranceSubTypeForDetailsOfSafetyRelatedIncidents` | duration |
| 250 | `RemarksForAssuranceOfDetailsOfSafetyRelatedIncidents` | duration |
| 251 | `WhetherMeasuresTakenByTheEntityToEnsureASafeAndHealthyWorkPlaceIsAssuredByAssurer` | duration |
| 252 | `AssuranceSubTypeForMeasuresTakenByTheEntityToEnsureASafeAndHealthyWorkPlace` | duration |
| 253 | `RemarksForAssuranceOfMeasuresTakenByTheEntityToEnsureASafeAndHealthyWorkPlace` | duration |
| 254 | `WhetherDetailsOfComplaintsMadeByEmployeesAndWorkersIsAssuredByAssurerAsPerP3` | duration |
| 255 | `AssuranceSubTypeForDetailsOfComplaintsMadeByEmployeesAndWorkersAsPerP3` | duration |
| 256 | `RemarksForAssuranceOfDetailsOfComplaintsMadeByEmployeesAndWorkersAsPerP3` | duration |
| 257 | `WhetherAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP3IsAssuredByAssurer` | duration |
| 258 | `AssuranceSubTypeForAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP3` | duration |
| 259 | `RemarksForAssuranceOfAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP3` | duration |
| 260 | `WhetherDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOfYourPlantsAndOfficesThatWereAssessedIsAssuredByAssurer` | duration |
| 261 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOfYourPlantsAndOfficesThatWereAssessed` | duration |
| 262 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOfYourPlantsAndOfficesThatWereAssessed` | duration |
| 263 | `TypeOfAssuranceForPrinciple3LeadershipIndicators` | duration |
| 264 | `AssurerHasAssuredWhetherTheEntityExtendAnyLifeInsuranceOrAnyCompensatoryPackageInTheEventOfDeathOfEmployees` | duration |
| 265 | `AssuranceSubTypeForWhetherTheEntityExtendAnyLifeInsuranceOrAnyCompensatoryPackageInTheEventOfDeathOfEmployees` | duration |
| 266 | `RemarksForAssuranceOfWhetherTheEntityExtendAnyLifeInsuranceOrAnyCompensatoryPackageInTheEventOfDeathOfEmployees` | duration |
| 267 | `WhetherDetailsOfMeasuresUndertakenByTheEntityToEnsureThatStatutoryDuesHaveBeenDeductedAndDepositedByTheValueChainPartnersIsAssuredByAssurer` | duration |
| 268 | `AssuranceSubTypeForDetailsOfMeasuresUndertakenByTheEntityToEnsureThatStatutoryDuesHaveBeenDeductedAndDepositedByTheValueChainPartners` | duration |
| 269 | `RemarksForAssuranceOfDetailsOfMeasuresUndertakenByTheEntityToEnsureThatStatutoryDuesHaveBeenDeductedAndDepositedByTheValueChainPartners` | duration |
| 270 | `WhetherDetailsOfNumberOfEmployeesOrWorkersHavingSufferedHighConsequenceWorkRelatedInjuryOrIllHealthOrFatalitiesWhoOrWhoseFamilyMembersAreRehabilitatedAndPlacedInSuitableEmploymentIsAssuredByAssurer` | duration |
| 271 | `AssuranceSubTypeForDetailsOfNumberOfEmployeesOrWorkersHavingSufferedHighConsequenceWorkRelatedInjuryOrIllHealthOrFatalitiesWhoOrWhoseFamilyMembersAreRehabilitatedAndPlacedInSuitableEmployment` | duration |
| 272 | `RemarksForAssuranceOfDetailsOfNumberOfEmployeesOrWorkersHavingSufferedHighConsequenceWorkRelatedInjuryOrIllHealthOrFatalitiesWhoOrWhoseFamilyMembersAreRehabilitatedAndPlacedInSuitableEmployment` | duration |
| 273 | `AssurerHasAssuredWhetherTheEntityProvideTransitionAssistanceProgramsToFacilitateContinuedEmployabilityAndTheManagementOfCareerEndingsResultingFromRetirementOrTerminationOfEmployment` | duration |
| 274 | `AssuranceSubTypeForWhetherTheEntityProvideTransitionAssistanceProgramsToFacilitateContinuedEmployabilityAndTheManagementOfCareerEndingsResultingFromRetirementOrTerminationOfEmployment` | duration |
| 275 | `RemarksForAssuranceOfWhetherTheEntityProvideTransitionAssistanceProgramsToFacilitateContinuedEmployabilityAndTheManagementOfCareerEndingsResultingFromRetirementOrTerminationOfEmployment` | duration |
| 276 | `WhetherDetailsOnAssessmentOfValueChainPartnersP3IsAssuredByAssurer` | duration |
| 277 | `AssuranceSubTypeForDetailsOnAssessmentOfValueChainPartnersP3` | duration |
| 278 | `RemarksForAssuranceOfDetailsOnAssessmentOfValueChainPartnersP3` | duration |
| 279 | `WhetherDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOnAssessmentOfValueChainPartnersIsAssuredByAssurer` | duration |
| 280 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOnAssessmentOfValueChainPartners` | duration |
| 281 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOnAssessmentOfValueChainPartners` | duration |
| 282 | `TypeOfAssuranceForPrinciple4EssentialIndicators` | duration |
| 283 | `WhetherTheProcessesForIdentifyingKeyStakeholderGroupsOfTheEntityIsAssuredByAssurer` | duration |
| 284 | `AssuranceSubTypeForTheProcessesForIdentifyingKeyStakeholderGroupsOfTheEntity` | duration |
| 285 | `RemarksForAssuranceOfTheProcessesForIdentifyingKeyStakeholderGroupsOfTheEntity` | duration |
| 286 | `WhetherListStakeholderGroupsIdentifiedAsKeyForYourEntityAndTheFrequencyOfEngagementWithEachStakeholderGroupIsAssuredByAssurer` | duration |
| 287 | `AssuranceSubTypeForListStakeholderGroupsIdentifiedAsKeyForYourEntityAndTheFrequencyOfEngagementWithEachStakeholderGroup` | duration |
| 288 | `RemarksForAssuranceOfListStakeholderGroupsIdentifiedAsKeyForYourEntityAndTheFrequencyOfEngagementWithEachStakeholderGroup` | duration |
| 289 | `TypeOfAssuranceForPrinciple4LeadershipIndicators` | duration |
| 290 | `WhetherTheProcessesForConsultationBetweenStakeholdersAndTheBoardOnEconomicEnvironmentalAndSocialTopicsOrIfConsultationIsDelegatedHowIsFeedbackFromSuchConsultationsProvidedToTheBoardIsAssuredByAssurer` | duration |
| 291 | `AssuranceSubTypeForTheProcessesForConsultationBetweenStakeholdersAndTheBoardOnEconomicEnvironmentalAndSocialTopicsOrIfConsultationIsDelegatedHowIsFeedbackFromSuchConsultationsProvidedToTheBoard` | duration |
| 292 | `RemarksForAssuranceOfTheProcessesForConsultationBetweenStakeholdersAndTheBoardOnEconomicEnvironmentalAndSocialTopicsOrIfConsultationIsDelegatedHowIsFeedbackFromSuchConsultationsProvidedToTheBoard` | duration |
| 293 | `AssurerHasAssuredWhetherStakeholderConsultationIsUsedToSupportTheIdentificationAndManagementOfEnvironmentalAndSocialTopics` | duration |
| 294 | `AssuranceSubTypeForWhetherStakeholderConsultationIsUsedToSupportTheIdentificationAndManagementOfEnvironmentalAndSocialTopics` | duration |
| 295 | `RemarksForAssuranceOfWhetherStakeholderConsultationIsUsedToSupportTheIdentificationAndManagementOfEnvironmentalAndSocialTopics` | duration |
| 296 | `WhetherDetailsOfInstancesOfEngagementWithAndActionsTakenToAddressTheConcernsOfVulnerableOrMarginalizedStakeholderGroupsIsAssuredByAssurer` | duration |
| 297 | `AssuranceSubTypeForDetailsOfInstancesOfEngagementWithAndActionsTakenToAddressTheConcernsOfVulnerableOrMarginalizedStakeholderGroups` | duration |
| 298 | `RemarksForAssuranceOfDetailsOfInstancesOfEngagementWithAndActionsTakenToAddressTheConcernsOfVulnerableOrMarginalizedStakeholderGroups` | duration |
| 299 | `TypeOfAssuranceForPrinciple5EssentialIndicators` | duration |
| 300 | `WhetherEmployeesAndWorkersWhoHaveBeenProvidedTrainingOnHumanRightsIssuesAndPoliciesOfTheEntityIsAssuredByAssurer` | duration |
| 301 | `AssuranceSubTypeForEmployeesAndWorkersWhoHaveBeenProvidedTrainingOnHumanRightsIssuesAndPoliciesOfTheEntity` | duration |
| 302 | `RemarksForAssuranceOfEmployeesAndWorkersWhoHaveBeenProvidedTrainingOnHumanRightsIssuesAndPoliciesOfTheEntity` | duration |
| 303 | `WhetherDetailsOfMinimumWagesPaidToEmployeesAndWorkersIsAssuredByAssurer` | duration |
| 304 | `AssuranceSubTypeForDetailsOfMinimumWagesPaidToEmployeesAndWorkers` | duration |
| 305 | `RemarksForAssuranceOfDetailsOfMinimumWagesPaidToEmployeesAndWorkers` | duration |
| 306 | `WhetherDetailsOfMedianOfRemunerationOrSalaryOrWagesAndWagesPaidToFemaleIsAssuredByAssurer` | duration |
| 307 | `AssuranceSubTypeForDetailsOfMedianOfRemunerationOrSalaryOrWagesAndWagesPaidToFemale` | duration |
| 308 | `RemarksForAssuranceOfDetailsOfMedianOfRemunerationOrSalaryOrWagesAndWagesPaidToFemale` | duration |
| 309 | `AssurerHasAssuredWhetherDoYouHaveAFocalPointResponsibleForAddressingHumanRightsImpactsOrIssuesCausedOrContributedToByTheBusiness` | duration |
| 310 | `AssuranceSubTypeForWhetherDoYouHaveAFocalPointResponsibleForAddressingHumanRightsImpactsOrIssuesCausedOrContributedToByTheBusiness` | duration |
| 311 | `RemarksForAssuranceOfWhetherDoYouHaveAFocalPointResponsibleForAddressingHumanRightsImpactsOrIssuesCausedOrContributedToByTheBusiness` | duration |
| 312 | `WhetherTheInternalMechanismsInPlaceToRedressGrievancesRelatedToHumanRightsIssuesIsAssuredByAssurer` | duration |
| 313 | `AssuranceSubTypeForTheInternalMechanismsInPlaceToRedressGrievancesRelatedToHumanRightsIssues` | duration |
| 314 | `RemarksForAssuranceOfTheInternalMechanismsInPlaceToRedressGrievancesRelatedToHumanRightsIssues` | duration |
| 315 | `WhetherDetailsOfComplaintsMadeByEmployeesAndWorkersIsAssuredByAssurerAsPerP5` | duration |
| 316 | `AssuranceSubTypeForDetailsOfComplaintsMadeByEmployeesAndWorkersAsPerP5` | duration |
| 317 | `RemarksForAssuranceOfDetailsOfComplaintsMadeByEmployeesAndWorkersAsPerP5` | duration |
| 318 | `WhetherComplaintsFiledUnderTheSexualHarassmentOfWomenAtWorkplaceIsAssuredByAssurer` | duration |
| 319 | `AssuranceSubTypeForComplaintsFiledUnderTheSexualHarassmentOfWomenAtWorkplace` | duration |
| 320 | `RemarksForAssuranceOfComplaintsFiledUnderTheSexualHarassmentOfWomenAtWorkplace` | duration |
| 321 | `WhetherMechanismsToPreventAdverseConsequencesToTheComplainantInDiscriminationAndHarassmentCasesIsAssuredByAssurer` | duration |
| 322 | `AssuranceSubTypeForMechanismsToPreventAdverseConsequencesToTheComplainantInDiscriminationAndHarassmentCases` | duration |
| 323 | `RemarksForAssuranceOfMechanismsToPreventAdverseConsequencesToTheComplainantInDiscriminationAndHarassmentCases` | duration |
| 324 | `WhetherHumanRightsRequirementsFormPartOfYourBusinessAgreementsAndContractsIsAssuredByAssurer` | duration |
| 325 | `AssuranceSubTypeForHumanRightsRequirementsFormPartOfYourBusinessAgreementsAndContracts` | duration |
| 326 | `RemarksForAssuranceOfHumanRightsRequirementsFormPartOfYourBusinessAgreementsAndContracts` | duration |
| 327 | `WhetherAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP5IsAssuredByAssurer` | duration |
| 328 | `AssuranceSubTypeForAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP5` | duration |
| 329 | `RemarksForAssuranceOfAssessmentsOfYourPlantsAndOfficesThatWereAssessedForTheYearP5` | duration |
| 330 | `WhetherDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfPlantAndOfficeIsAssuredByAssurer` | duration |
| 331 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfPlantAndOffice` | duration |
| 332 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfPlantAndOffice` | duration |
| 333 | `TypeOfAssuranceForPrinciple5LeadershipIndicators` | duration |
| 334 | `WhetherDetailsOfABusinessProcessBeingModifiedOrIntroducedAsAResultOfAddressingHumanRightsGrievancesOrComplaintsIsAssuredByAssurer` | duration |
| 335 | `AssuranceSubTypeForDetailsOfABusinessProcessBeingModifiedOrIntroducedAsAResultOfAddressingHumanRightsGrievancesOrComplaints` | duration |
| 336 | `RemarksForAssuranceOfDetailsOfABusinessProcessBeingModifiedOrIntroducedAsAResultOfAddressingHumanRightsGrievancesOrComplaints` | duration |
| 337 | `WhetherDetailsOfTheScopeAndCoverageOfAnyHumanRightsDueDiligenceConductedIsAssuredByAssurer` | duration |
| 338 | `AssuranceSubTypeForDetailsOfTheScopeAndCoverageOfAnyHumanRightsDueDiligenceConducted` | duration |
| 339 | `RemarksForAssuranceOfDetailsOfTheScopeAndCoverageOfAnyHumanRightsDueDiligenceConducted` | duration |
| 340 | `AssurerHasAssuredWhetherThePremiseOrOfficeOfTheEntityAccessibleToDifferentlyAbledVisitorsAsPerTheRequirementsOfTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 341 | `AssuranceSubTypeForWhetherThePremiseOrOfficeOfTheEntityAccessibleToDifferentlyAbledVisitorsAsPerTheRequirementsOfTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 342 | `RemarksForAssuranceOfWhetherThePremiseOrOfficeOfTheEntityAccessibleToDifferentlyAbledVisitorsAsPerTheRequirementsOfTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 343 | `WhetherDetailsOnAssessmentOfValueChainPartnersP5IsAssuredByAssurer` | duration |
| 344 | `AssuranceSubTypeForDetailsOnAssessmentOfValueChainPartnersP5` | duration |
| 345 | `RemarksForAssuranceOfDetailsOnAssessmentOfValueChainPartnersP5` | duration |
| 346 | `WhetherDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfValueChainPartnerIsAssuredByAssurer` | duration |
| 347 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfValueChainPartner` | duration |
| 348 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfValueChainPartner` | duration |
| 349 | `TypeOfAssuranceForPrinciple6EssentialIndicators` | duration |
| 350 | `WhetherDetailsOfTotalEnergyConsumptionInJoulesOrMultiplesAndEnergyIntensityIsAssuredByAssurer` | instant |
| 351 | `AssuranceSubTypeForDetailsOfTotalEnergyConsumptionInJoulesOrMultiplesAndEnergyIntensity` | instant |
| 352 | `RemarksForAssuranceOfDetailsOfTotalEnergyConsumptionInJoulesOrMultiplesAndEnergyIntensity` | instant |
| 353 | `AssurerHasAssuredWhetherTheEntityHaveAnySitesOrFacilitiesIdentifiedAsDesignatedConsumersUnderThePerformanceAchieveAndTradeSchemeOfTheGovernmentOfIndia` | duration |
| 354 | `AssuranceSubTypeForWhetherTheEntityHaveAnySitesOrFacilitiesIdentifiedAsDesignatedConsumersUnderThePerformanceAchieveAndTradeSchemeOfTheGovernmentOfIndia` | duration |
| 355 | `RemarksForAssuranceOfWhetherTheEntityHaveAnySitesOrFacilitiesIdentifiedAsDesignatedConsumersUnderThePerformanceAchieveAndTradeSchemeOfTheGovernmentOfIndia` | duration |
| 356 | `WhetherDetailsOfTheDisclosuresRelatedToWaterWithdrawalIsAssuredByAssurer` | duration |
| 357 | `AssuranceSubTypeForDetailsOfTheDisclosuresRelatedToWaterWithdrawal` | duration |
| 358 | `RemarksForAssuranceOfDetailsOfTheDisclosuresRelatedToWaterWithdrawal` | duration |
| 359 | `WhetherDetailsOfTheDisclosuresRelatedToWaterDischargedIsAssuredByAssurer` | duration |
| 360 | `AssuranceSubTypeForDetailsOfTheDisclosuresRelatedToWaterDischarged` | duration |
| 361 | `RemarksForAssuranceOfDetailsOfTheDisclosuresRelatedToWaterDischarged` | duration |
| 362 | `WhetherTheEntityImplementedAMechanismForZeroLiquidDischargeIsAssuredByAssurer` | duration |
| 363 | `AssuranceSubTypeForTheEntityImplementedAMechanismForZeroLiquidDischarge` | duration |
| 364 | `RemarksForAssuranceOfTheEntityImplementedAMechanismForZeroLiquidDischarge` | duration |
| 365 | `WhetherDetailsOfAirEmissionsOtherThanGhgEmissionsByTheEntityIsAssuredByAssurer` | duration |
| 366 | `AssuranceSubTypeForDetailsOfAirEmissionsOtherThanGhgEmissionsByTheEntity` | duration |
| 367 | `RemarksForAssuranceOfDetailsOfAirEmissionsOtherThanGhgEmissionsByTheEntity` | duration |
| 368 | `WhetherDetailsOfGreenHouseGasEmissionsAndItsIntensityIsAssuredByAssurer` | duration |
| 369 | `AssuranceSubTypeForDetailsOfGreenHouseGasEmissionsAndItsIntensity` | duration |
| 370 | `RemarksForAssuranceOfDetailsOfGreenHouseGasEmissionsAndItsIntensity` | duration |
| 371 | `AssurerHasAssuredWhetherTheEntityHaveAnyProjectRelatedToReducingGreenHouseGasEmission` | duration |
| 372 | `AssuranceSubTypeForWhetherTheEntityHaveAnyProjectRelatedToReducingGreenHouseGasEmission` | duration |
| 373 | `RemarksForAssuranceOfWhetherTheEntityHaveAnyProjectRelatedToReducingGreenHouseGasEmission` | duration |
| 374 | `WhetherDetailsRelatedToWasteManagementByTheEntityIsAssuredByAssurer` | duration |
| 375 | `AssuranceSubTypeForDetailsRelatedToWasteManagementByTheEntity` | duration |
| 376 | `RemarksForAssuranceOfDetailsRelatedToWasteManagementByTheEntity` | duration |
| 377 | `WhetherDetailsOfWasteManagementPracticesAdoptedInYourEstablishmentsAndTheStrategyAdoptedByCompanyToReduceUsageOfHazardousAndToxicChemicalsIsAssuredByAssurer` | duration |
| 378 | `AssuranceSubTypeForDetailsOfWasteManagementPracticesAdoptedInYourEstablishmentsAndTheStrategyAdoptedByCompanyToReduceUsageOfHazardousAndToxicChemicals` | duration |
| 379 | `RemarksForAssuranceOfDetailsOfWasteManagementPracticesAdoptedInYourEstablishmentsAndTheStrategyAdoptedByCompanyToReduceUsageOfHazardousAndToxicChemicals` | duration |
| 380 | `WhetherDetailsOfOperationsOrOfficesInOrAroundEcologicallySensitiveAreasWhereEnvironmentalApprovalsOrClearancesAreRequiredIsAssuredByAssurer` | duration |
| 381 | `AssuranceSubTypeForDetailsOfOperationsOrOfficesInOrAroundEcologicallySensitiveAreasWhereEnvironmentalApprovalsOrClearancesAreRequired` | duration |
| 382 | `RemarksForAssuranceOfDetailsOfOperationsOrOfficesInOrAroundEcologicallySensitiveAreasWhereEnvironmentalApprovalsOrClearancesAreRequired` | duration |
| 383 | `WhetherDetailsOfEnvironmentalImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLawsIsAssuredByAssurer` | duration |
| 384 | `AssuranceSubTypeForDetailsOfEnvironmentalImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLaws` | duration |
| 385 | `RemarksForAssuranceOfDetailsOfEnvironmentalImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLaws` | duration |
| 386 | `AssurerHasAssuredWhetherTheEntityCompliantWithTheApplicableEnvironmentalLaw` | duration |
| 387 | `AssuranceSubTypeForWhetherTheEntityCompliantWithTheApplicableEnvironmentalLaw` | duration |
| 388 | `RemarksForAssuranceOfWhetherTheEntityCompliantWithTheApplicableEnvironmentalLaw` | duration |
| 389 | `TypeOfAssuranceForPrinciple6LeadershipIndicators` | duration |
| 390 | `WhetherWaterWithdrawalOrConsumptionAndDischargeInAreasOfWaterStressInKilolitresIsAssuredByAssurer` | duration |
| 391 | `AssuranceSubTypeForWaterWithdrawalOrConsumptionAndDischargeInAreasOfWaterStressInKilolitres` | duration |
| 392 | `RemarksForAssuranceOfWaterWithdrawalOrConsumptionAndDischargeInAreasOfWaterStressInKilolitres` | duration |
| 393 | `WhetherDetailsOfTotalScope3EmissionsAndItsIntensityIsAssuredByAssurer` | instant |
| 394 | `AssuranceSubTypeForDetailsOfTotalScope3EmissionsAndItsIntensity` | instant |
| 395 | `RemarksForAssuranceOfDetailsOfTotalScope3EmissionsAndItsIntensity` | instant |
| 396 | `WhetherDetailsOfSignificantDirectAndIndirectImpactOfTheEntityOnBiodiversityInSuchAreasAlongWithPreventionAndRemediationActivitiesIsAssuredByAssurer` | duration |
| 397 | `AssuranceSubTypeForDetailsOfSignificantDirectAndIndirectImpactOfTheEntityOnBiodiversityInSuchAreasAlongWithPreventionAndRemediationActivities` | duration |
| 398 | `RemarksForAssuranceOfDetailsOfSignificantDirectAndIndirectImpactOfTheEntityOnBiodiversityInSuchAreasAlongWithPreventionAndRemediationActivities` | duration |
| 399 | `WhetherTheEntityHasUndertakenAnySpecificInitiativesOrUsedInnovativeTechnologyOrSolutionsToImproveResourceEfficiencyIsAssuredByAssurer` | duration |
| 400 | `AssuranceSubTypeForTheEntityHasUndertakenAnySpecificInitiativesOrUsedInnovativeTechnologyOrSolutionsToImproveResourceEfficiency` | duration |
| 401 | `RemarksForAssuranceOfTheEntityHasUndertakenAnySpecificInitiativesOrUsedInnovativeTechnologyOrSolutionsToImproveResourceEfficiency` | duration |
| 402 | `AssurerHasAssuredWhetherTheEntityHaveABusinessContinuityAndDisasterManagementPlan` | duration |
| 403 | `AssuranceSubTypeForWhetherTheEntityHaveABusinessContinuityAndDisasterManagementPlan` | duration |
| 404 | `RemarksForAssuranceOfWhetherTheEntityHaveABusinessContinuityAndDisasterManagementPlan` | duration |
| 405 | `WhetherDiscloseAnySignificantAdverseImpactToTheEnvironmentArisingFromTheValueChainOfTheEntityWhatMitigationOrAdaptationMeasuresHaveBeenTakenByTheEntityInThisRegardIsAssuredByAssurer` | duration |
| 406 | `AssuranceSubTypeForDiscloseAnySignificantAdverseImpactToTheEnvironmentArisingFromTheValueChainOfTheEntityWhatMitigationOrAdaptationMeasuresHaveBeenTakenByTheEntityInThisRegard` | duration |
| 407 | `RemarksForAssuranceOfDiscloseAnySignificantAdverseImpactToTheEnvironmentArisingFromTheValueChainOfTheEntityWhatMitigationOrAdaptationMeasuresHaveBeenTakenByTheEntityInThisRegard` | duration |
| 408 | `WhetherPercentageOfValueChainPartnersByValueOfBusinessDoneWithSuchPartnersThatWereAssessedForEnvironmentalImpactsIsAssuredByAssurer` | duration |
| 409 | `AssuranceSubTypeForPercentageOfValueChainPartnersByValueOfBusinessDoneWithSuchPartnersThatWereAssessedForEnvironmentalImpacts` | duration |
| 410 | `RemarksForAssuranceOfPercentageOfValueChainPartnersByValueOfBusinessDoneWithSuchPartnersThatWereAssessedForEnvironmentalImpacts` | duration |
| 411 | `WhetherGreenCreditsHaveBeenGeneratedOrProcuredByTheListedEntityAndTopTenValueChainPartnersIsAssuredByAssurer` | duration |
| 412 | `AssuranceSubTypeForGreenCreditsHaveBeenGeneratedOrProcuredByTheListedEntityAndTopTenValueChainPartnersIsAssuredByAssurer` | duration |
| 413 | `RemarksForAssuranceOfGreenCreditsHaveBeenGeneratedOrProcuredByTheListedEntityAndTopTenValueChainPartnersIsAssuredByAssurer` | duration |
| 414 | `TypeOfAssuranceForPrinciple7EssentialIndicators` | duration |
| 415 | `WhetherTheEntityIsAMemberOfOrAffiliatedToTradeAndIndustryChambersOrAssociationsDeterminedBasedOnTheTotalMembersOfSuchBodyIsAssuredByAssurer` | instant |
| 416 | `AssuranceSubTypeForTheEntityIsAMemberOfOrAffiliatedToTradeAndIndustryChambersOrAssociationsDeterminedBasedOnTheTotalMembersOfSuchBody` | instant |
| 417 | `RemarksForAssuranceOfTheEntityIsAMemberOfOrAffiliatedToTradeAndIndustryChambersOrAssociationsDeterminedBasedOnTheTotalMembersOfSuchBody` | instant |
| 418 | `WhetherDetailsOfCorrectiveActionTakenOrUnderwayOnAnyIssuesRelatedToAntiCompetitiveConductByTheEntityBasedOnAdverseOrdersFromRegulatoryAuthoritiesIsAssuredByAssurer` | duration |
| 419 | `AssuranceSubTypeForDetailsOfCorrectiveActionTakenOrUnderwayOnAnyIssuesRelatedToAntiCompetitiveConductByTheEntityBasedOnAdverseOrdersFromRegulatoryAuthorities` | duration |
| 420 | `RemarksForAssuranceOfDetailsOfCorrectiveActionTakenOrUnderwayOnAnyIssuesRelatedToAntiCompetitiveConductByTheEntityBasedOnAdverseOrdersFromRegulatoryAuthorities` | duration |
| 421 | `TypeOfAssuranceForPrinciple7LeadershipIndicators` | duration |
| 422 | `WhetherDetailsOfPublicPolicyPositionsAdvocatedByTheEntityIsAssuredByAssurer` | duration |
| 423 | `AssuranceSubTypeForDetailsOfPublicPolicyPositionsAdvocatedByTheEntity` | duration |
| 424 | `RemarksForAssuranceOfDetailsOfPublicPolicyPositionsAdvocatedByTheEntity` | duration |
| 425 | `TypeOfAssuranceForPrinciple8EssentialIndicators` | duration |
| 426 | `WhetherDetailsOfSocialImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLawsIsAssuredByAssurer` | duration |
| 427 | `AssuranceSubTypeForDetailsOfSocialImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLaws` | duration |
| 428 | `RemarksForAssuranceOfDetailsOfSocialImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLaws` | duration |
| 429 | `WhetherDetailsOfProjectsForWhichOngoingRehabilitationAndResettlementIsBeingUndertakenByEntityIsAssuredByAssurer` | duration |
| 430 | `AssuranceSubTypeForDetailsOfProjectsForWhichOngoingRehabilitationAndResettlementIsBeingUndertakenByEntity` | duration |
| 431 | `RemarksForAssuranceOfDetailsOfProjectsForWhichOngoingRehabilitationAndResettlementIsBeingUndertakenByEntity` | duration |
| 432 | `WhetherDescribeTheMechanismsToReceiveAndRedressGrievancesOfTheCommunityIsAssuredByAssurer` | duration |
| 433 | `AssuranceSubTypeForDescribeTheMechanismsToReceiveAndRedressGrievancesOfTheCommunity` | duration |
| 434 | `RemarksForAssuranceOfDescribeTheMechanismsToReceiveAndRedressGrievancesOfTheCommunity` | duration |
| 435 | `WhetherPercentageOfInputMaterialInputsToTotalInputsByValueSourcedFromSuppliersIsAssuredByAssurer` | instant |
| 436 | `AssuranceSubTypeForPercentageOfInputMaterialInputsToTotalInputsByValueSourcedFromSuppliers` | instant |
| 437 | `RemarksForAssuranceOfPercentageOfInputMaterialInputsToTotalInputsByValueSourcedFromSuppliers` | instant |
| 438 | `WhetherJobCreationInSmallerTownsDiscloseWagesPaidToPersonsEmployedIncludingEmployeesOrWorkersEmployedOnAPermanentOrNonPermanentOrOnContractBasisIsAssuredByAssurer` | duration |
| 439 | `AssuranceSubTypeForJobCreationInSmallerTownsDiscloseWagesPaidToPersonsEmployedIncludingEmployeesOrWorkersEmployedOnAPermanentOrNonPermanentOrOnContractBasis` | duration |
| 440 | `RemarksForAssuranceOfJobCreationInSmallerTownsDiscloseWagesPaidToPersonsEmployedIncludingEmployeesOrWorkersEmployedOnAPermanentOrNonPermanentOrOnContractBasis` | duration |
| 441 | `TypeOfAssuranceForPrinciple8LeadershipIndicators` | duration |
| 442 | `WhetherDetailsOfActionsTakenToMitigateAnyNegativeSocialImpactsIdentifiedInTheSocialImpactAssessmentsIsAssuredByAssurer` | duration |
| 443 | `AssuranceSubTypeForDetailsOfActionsTakenToMitigateAnyNegativeSocialImpactsIdentifiedInTheSocialImpactAssessments` | duration |
| 444 | `RemarksForAssuranceOfDetailsOfActionsTakenToMitigateAnyNegativeSocialImpactsIdentifiedInTheSocialImpactAssessments` | duration |
| 445 | `WhetherDetailsOfCSRProjectsUndertakenInDesignatedAspirationalDistrictsAsIdentifiedByGovernmentBodiesIsAssuredByAssurer` | duration |
| 446 | `AssuranceSubTypeForDetailsOfCSRProjectsUndertakenInDesignatedAspirationalDistrictsAsIdentifiedByGovernmentBodies` | duration |
| 447 | `RemarksForAssuranceOfDetailsOfCSRProjectsUndertakenInDesignatedAspirationalDistrictsAsIdentifiedByGovernmentBodies` | duration |
| 448 | `WhetherAPreferentialProcurementPolicyWherePreferenceToPurchaseFromSuppliersComprisingMarginalizedOrVulnerableGroupsAndItsPercentageOfTotalProcurementByValueDoesItConstituteIsAssuredByAssurer` | instant |
| 449 | `AssuranceSubTypeForAPreferentialProcurementPolicyWherePreferenceToPurchaseFromSuppliersComprisingMarginalizedOrVulnerableGroupsAndItsPercentageOfTotalProcurementByValueDoesItConstitute` | instant |
| 450 | `RemarksForAssuranceOfAPreferentialProcurementPolicyWherePreferenceToPurchaseFromSuppliersComprisingMarginalizedOrVulnerableGroupsAndItsPercentageOfTotalProcurementByValueDoesItConstitute` | instant |
| 451 | `WhetherDetailsOfTheBenefitsDerivedAndSharedFromTheIntellectualPropertiesOwnedOrAcquiredIsAssuredByAssurer` | duration |
| 452 | `AssuranceSubTypeForDetailsOfTheBenefitsDerivedAndSharedFromTheIntellectualPropertiesOwnedOrAcquired` | duration |
| 453 | `RemarksForAssuranceOfDetailsOfTheBenefitsDerivedAndSharedFromTheIntellectualPropertiesOwnedOrAcquired` | duration |
| 454 | `WhetherDetailsOfCorrectiveActionsTakenOrUnderwayBasedOnAnyAdverseOrderInIntellectualPropertyRelatedDisputesWhereinUsageOfTraditionalKnowledgeIsInvolvedIsAssuredByAssurer` | duration |
| 455 | `AssuranceSubTypeForDetailsOfCorrectiveActionsTakenOrUnderwayBasedOnAnyAdverseOrderInIntellectualPropertyRelatedDisputesWhereinUsageOfTraditionalKnowledgeIsInvolved` | duration |
| 456 | `RemarksForAssuranceOfDetailsOfCorrectiveActionsTakenOrUnderwayBasedOnAnyAdverseOrderInIntellectualPropertyRelatedDisputesWhereinUsageOfTraditionalKnowledgeIsInvolved` | duration |
| 457 | `WhetherDetailsOfBeneficiariesOfCSRProjectsIsAssuredByAssurer` | duration |
| 458 | `AssuranceSubTypeForDetailsOfBeneficiariesOfCSRProjects` | duration |
| 459 | `RemarksForAssuranceOfDetailsOfBeneficiariesOfCSRProjects` | duration |
| 460 | `TypeOfAssuranceForPrinciple9EssentialIndicators` | duration |
| 461 | `WhetherTheMechanismsInPlaceToReceiveAndRespondToConsumerComplaintsAndFeedbackIsAssuredByAssurer` | duration |
| 462 | `AssuranceSubTypeForTheMechanismsInPlaceToReceiveAndRespondToConsumerComplaintsAndFeedback` | duration |
| 463 | `RemarksForAssuranceOfTheMechanismsInPlaceToReceiveAndRespondToConsumerComplaintsAndFeedback` | duration |
| 464 | `WhetherTurnoverOfProductsAndOrServicesAsAPercentageOfTurnoverFromAllProductsOrServiceThatCarryInformationAboutAsAPercentageToTotalTurnoverIsAssuredByAssurer` | instant |
| 465 | `AssuranceSubTypeForTurnoverOfProductsAndOrServicesAsAPercentageOfTurnoverFromAllProductsOrServiceThatCarryInformationAboutAsAPercentageToTotalTurnover` | instant |
| 466 | `RemarksForAssuranceOfTurnoverOfProductsAndOrServicesAsAPercentageOfTurnoverFromAllProductsOrServiceThatCarryInformationAboutAsAPercentageToTotalTurnover` | instant |
| 467 | `WhetherDetailsOfNumberOfConsumerComplaintsP9IsAssuredByAssurer` | duration |
| 468 | `AssuranceSubTypeForDetailsOfNumberOfConsumerComplaintsP9` | duration |
| 469 | `RemarksForAssuranceOfDetailsOfNumberOfConsumerComplaintsP9` | duration |
| 470 | `WhetherDetailsOfInstancesOfProductRecallsOnAccountOfSafetyIssuesIsAssuredByAssurer` | duration |
| 471 | `AssuranceSubTypeForDetailsOfInstancesOfProductRecallsOnAccountOfSafetyIssues` | duration |
| 472 | `RemarksForAssuranceOfDetailsOfInstancesOfProductRecallsOnAccountOfSafetyIssues` | duration |
| 473 | `AssurerHasAssuredWhetherTheEntityHaveAFrameworkOrPolicyOnCyberSecurityAndRisksRelatedToDataPrivacy` | duration |
| 474 | `AssuranceSubTypeForWhetherTheEntityHaveAFrameworkOrPolicyOnCyberSecurityAndRisksRelatedToDataPrivacy` | duration |
| 475 | `RemarksForAssuranceOfWhetherTheEntityHaveAFrameworkOrPolicyOnCyberSecurityAndRisksRelatedToDataPrivacy` | duration |
| 476 | `WhetherDetailsOfAnyCorrectiveActionsTakenOrUnderwayOnIssuesRelatingToAdvertisingAndDeliveryOfEssentialServicesOrCyberSecurityAndDataPrivacyOrRecallsOrPenaltyOrActionTakenByRegulatoryAuthoritiesOnSafetyOfProductsOrServicesIsAssuredByAssurer` | duration |
| 477 | `AssuranceSubTypeForDetailsOfAnyCorrectiveActionsTakenOrUnderwayOnIssuesRelatingToAdvertisingAndDeliveryOfEssentialServicesOrCyberSecurityAndDataPrivacyOrRecallsOrPenaltyOrActionTakenByRegulatoryAuthoritiesOnSafetyOfProductsOrServices` | duration |
| 478 | `RemarksForAssuranceOfDetailsOfAnyCorrectiveActionsTakenOrUnderwayOnIssuesRelatingToAdvertisingAndDeliveryOfEssentialServicesOrCyberSecurityAndDataPrivacyOrRecallsOrPenaltyOrActionTakenByRegulatoryAuthoritiesOnSafetyOfProductsOrServices` | duration |
| 479 | `WhetherDataBreachesInformationLikeNumberOfInstancesOfDataBreachesAlongWithImpactAndPercentageOfDataBreachesInvolvingPersonallyIdentifiableInformationOfCustomersIsAssuredByAssurer` | duration |
| 480 | `AssuranceSubTypeForDataBreachesInformationLikeNumberOfInstancesOfDataBreachesAlongWithImpactAndPercentageOfDataBreachesInvolvingPersonallyIdentifiableInformationOfCustomers` | duration |
| 481 | `RemarksForAssuranceOfDataBreachesInformationLikeNumberOfInstancesOfDataBreachesAlongWithImpactAndPercentageOfDataBreachesInvolvingPersonallyIdentifiableInformationOfCustomers` | duration |
| 482 | `TypeOfAssuranceForPrinciple9LeadershipIndicators` | duration |
| 483 | `WhetherWeblinkWhereInformationOnProductsAndServicesOfTheEntityCanBeAccessedIsAssuredByAssurer` | duration |
| 484 | `AssuranceSubTypeForWeblinkWhereInformationOnProductsAndServicesOfTheEntityCanBeAccessed` | duration |
| 485 | `RemarksForAssuranceOfWeblinkWhereInformationOnProductsAndServicesOfTheEntityCanBeAccessed` | duration |
| 486 | `WhetherStepsTakenToInformAndEducateConsumersAboutSafeAndResponsibleUsageOfProductsAndOrServicesIsAssuredByAssurer` | duration |
| 487 | `AssuranceSubTypeForStepsTakenToInformAndEducateConsumersAboutSafeAndResponsibleUsageOfProductsAndOrServices` | duration |
| 488 | `RemarksForAssuranceOfStepsTakenToInformAndEducateConsumersAboutSafeAndResponsibleUsageOfProductsAndOrServices` | duration |
| 489 | `WhetherMechanismsInPlaceToInformConsumersOfAnyRiskOfDisruptionOrDiscontinuationOfEssentialServicesIsAssuredByAssurer` | duration |
| 490 | `AssuranceSubTypeForMechanismsInPlaceToInformConsumersOfAnyRiskOfDisruptionOrDiscontinuationOfEssentialServices` | duration |
| 491 | `RemarksForAssuranceOfMechanismsInPlaceToInformConsumersOfAnyRiskOfDisruptionOrDiscontinuationOfEssentialServices` | duration |
| 492 | `AssurerHasAssuredWhetherTheEntityDisplayProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLaws` | duration |
| 493 | `AssuranceSubTypeForWhetherTheEntityDisplayProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLaws` | duration |
| 494 | `RemarksForAssuranceOfWhetherTheEntityDisplayProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLaws` | duration |
| 495 | `DescriptionOfMainActivity` | duration |
| 496 | `DescriptionOfBusinessActivity` | duration |
| 497 | `PercentageOfTotalTurnoverForBusinessActivities` | instant |
| 498 | `ProductOrServiceSoldByTheEntity` | duration |
| 499 | `NICCodeOfProductOrServiceSoldByTheEntity` | duration |
| 500 | `PercentageOfTotalTurnoverForProductOrServiceSold` | instant |
| 501 | `NumberOfLocations` | duration |
| 502 | `NumberOfStatesWhereMarketServedByTheEntity` | duration |
| 503 | `NumberOfCountriesWhereMarketServedByTheEntity` | duration |
| 504 | `PercentageOfContributionOfExportsInTheTotalTurnoverOfTheEntity` | instant |
| 505 | `ABriefOnTypesOfCustomersExplanatoryTextBlock` | duration |
| 506 | `NumberOfEmployeesOrWorkersIncludingDifferentlyAbled` | duration |
| 507 | `PercentageOfEmployeesOrWorkersIncludingDifferentlyAbled` | duration |
| 508 | `NumberOfDifferentlyAbledEmployeesOrWorkers` | duration |
| 509 | `PercentageOfDifferentlyAbledEmployeesOrWorkers` | duration |
| 510 | `TotalNumberOfBoardOfDirectors` | instant |
| 511 | `TotalNumberOfKeyManagementPersonnel` | instant |
| 512 | `NumberOfFemaleBoardOfDirectors` | duration |
| 513 | `NumberOfFemaleKeyManagementPersonnel` | duration |
| 514 | `PercentageOfFemaleBoardOfDirectors` | duration |
| 515 | `PercentageOfFemaleKeyManagementPersonnel` | duration |
| 516 | `TurnoverRate` | duration |
| 517 | `NameOfTheHoldingOrSubsidiaryAssociateCompaniesOrJointVentures` | duration |
| 518 | `CategoryOfCompany` | duration |
| 519 | `PercentageOfSharesHeldByListedEntity` | duration |
| 520 | `DoesCompanyParticipateInTheBusinessResponsibilityInitiativesOfTheListedEntity` | duration |
| 521 | `WhetherCSRIsApplicableAsPerSection135OfCompaniesAct2013` | duration |
| 522 | `Turnover` | duration |
| 523 | `NetWorth` | duration |
| 524 | `GrievanceRedressalMechanismInPlace` | duration |
| 525 | `DetailsForGrievanceRedressalMechanismInPlaceIsNotApplicableExplanatoryTextBlock` | duration |
| 526 | `WebLinkForGrievanceRedressPolicy` | duration |
| 527 | `NumberOfComplaintsFiledFromStakeHolderGroupDuringTheYear` | duration |
| 528 | `NumberOfComplaintsPendingFromStakeHolderGroupResolutionAtTheEndOfYear` | duration |
| 529 | `RemarksStakeHolderGroupFromWhomComplaintIsReceived` | duration |
| 530 | `NameOfStakeHolderGroup` | duration |
| 531 | `GrievanceRedressalMechanismInPlace` | duration |
| 532 | `DetailsForGrievanceRedressalMechanismInPlaceIsNotApplicableExplanatoryTextBlock` | duration |
| 533 | `WebLinkForGrievanceRedressPolicy` | duration |
| 534 | `NumberOfComplaintsFiledFromStakeHolderGroupDuringTheYear` | duration |
| 535 | `NumberOfComplaintsPendingFromStakeHolderGroupResolutionAtTheEndOfYear` | duration |
| 536 | `RemarksStakeHolderGroupFromWhomComplaintIsReceived` | duration |
| 537 | `MaterialIssueIdentified` | duration |
| 538 | `IndicateWhetherRiskOrOpportunity` | duration |
| 539 | `RationaleForIdentifyingTheRiskOpportunity` | duration |
| 540 | `InCaseOfRiskApproachToAdaptOrMitigate` | duration |
| 541 | `FinancialImplicationsOfTheRiskOrOpportunity` | duration |
| 542 | `NotesGeneralDisclosureExplanatoryTextBlock` | duration |

---

## Section B: Management and Process Disclosures

**Tag Count:** 33

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `WhetherYourEntitysPolicyOrPoliciesCoverEachPrincipleAndItsCoreElementsOfTheNGRBCs` | duration |
| 2 | `DetailsOfYourEntitysPolicyOrPoliciesHasNotApplicableEachPrincipleAndItsCoreElementsOfTheNGRBCsExplanatoryTextBlock` | duration |
| 3 | `HasThePolicyBeenApprovedByTheBoard` | duration |
| 4 | `DetailsOfThePolicyIsNotApplicableExplanatoryTextBlock` | duration |
| 5 | `WebLinkOfThePoliciesExplanatoryTextBlock` | duration |
| 6 | `WhetherTheEntityHasTranslatedThePolicyIntoProcedures` | duration |
| 7 | `DetailsOfTheEntityHasNotApplicableTranslatedThePolicyIntoProceduresExplanatoryTextBlock` | duration |
| 8 | `DoTheEnlistedPoliciesExtendToYourValueChainPartners` | duration |
| 9 | `TheEnlistedPoliciesDoNotApplicableExtendToYourValueChainPartnersExplanatoryTextBlock` | duration |
| 10 | `NameOfTheNationalAndInternationalCodesOrCertificationsOrLabelsOrStandardsAdoptedByYourEntityAndMappedToEachPrincipleExplanatoryTextBlock` | duration |
| 11 | `SpecificCommitmentsGoalsAndTargetsSetByTheEntityWithDefinedTimelinesExplanatoryTextBlock` | duration |
| 12 | `PerformanceOfTheEntityAgainstTheSpecificCommitmentsGoalsAndTargetsAlongWithReasonsInCaseTheSameAreNotMetExplanatoryTextBlock` | duration |
| 13 | `StatementByDirectorResponsibleForTheBusinessResponsibilityReportHighlightingESGRelatedChallengesTargetsAndAchievementsExplanatoryTextBlock` | duration |
| 14 | `DetailsOfTheHighestAuthorityResponsibleForImplementationAndOversightOfTheBusinessResponsibilityPolicyExplanatoryTextBlock` | duration |
| 15 | `DoesTheEntityHaveASpecifiedCommitteeOfTheBoardOrDirectorResponsibleForDecisionMakingOnSustainabilityRelatedIssues` | duration |
| 16 | `DetailsOfSpecifiedCommitteeOfTheBoardOrDirectorResponsibleForDecisionMakingOnSustainabilityRelatedIssuesExplanatoryTextBlock` | duration |
| 17 | `TheEntityHasNotApplicableASpecifiedCommitteeForDecisionMakingOnSustainabilityRelatedIssuesExplanatoryTextBlock` | duration |
| 18 | `PerformanceAgainstAbovePoliciesAndFollowUpActionIndicateWhetherReviewWasUndertakenBy` | duration |
| 19 | `DescriptionOfOtherCommitteeForPerformanceAgainstAbovePoliciesAndFollowUpAction` | duration |
| 20 | `ComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliancesIndicateWhetherReviewWasUndertakenBy` | duration |
| 21 | `DescriptionOfOtherCommitteeForComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectification` | duration |
| 22 | `PerformanceAgainstAbovePoliciesAndFollowUpActionFrequency` | duration |
| 23 | `DescriptionOfOtherFrequencyForPerformanceAgainstAbovePoliciesAndFollowUpAction` | duration |
| 24 | `ComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliancesFrequency` | duration |
| 25 | `DescriptionOfOtherFrequencyForComplianceWithStatutoryRequirementsOfRelevanceToThePrinciplesAndRectificationOfAnyNonCompliances` | duration |
| 26 | `HasTheEntityCarriedOutIndependentAssessmentEvaluationOfTheWorkingOfItsPoliciesByAnExternalAgency` | duration |
| 27 | `NameOfTheAgencyIfTheEntityCarriedOutIndependentAssessmentEvaluationOfTheWorkingOfItsPoliciesByAnExternalAgencyExplanatoryTextBlock` | duration |
| 28 | `TheEntityDoesNotConsiderThePrinciplesMaterialToItsBusiness` | duration |
| 29 | `TheEntityIsNotAtAStageWhereItIsInAPositionToFormulateAndImplementThePoliciesOnSpecifiedPrinciples` | duration |
| 30 | `TheEntityDoesNotHaveTheFinancialOrHumanAndTechnicalResourcesAvailableForTheTask` | duration |
| 31 | `ItIsPlannedToBeDoneInTheNextFinancialYear` | duration |
| 32 | `AnyOtherReasonsIfPoliciesNotCoverEachPrincipleAndItsCoreElementsOfTheNGRBCsExplanatoryTextBlock` | duration |
| 33 | `NotesManagementAndProcessDisclosuresExplanatoryTextBlock` | duration |

---

## Principle 1: Ethics, Transparency and Accountability

**Tag Count:** 77

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `TotalNumberOfTrainingAndAwarenessProgramsHeld` | instant |
| 2 | `TopicsOrPrinciplesCoveredUnderTheTrainingAndItsImpact` | duration |
| 3 | `PercentageOfPersonsInRespectiveCategoryCoveredByTheAwarenessProgrammes` | duration |
| 4 | `NGRBCPrincipleForPenaltyOrFine` | duration |
| 5 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutionsForPenaltyOrFine` | duration |
| 6 | `AmountOfFinesOrPenalties` | duration |
| 7 | `BriefOfTheMonetaryCaseForPenaltyOrFineExplanatoryTextBlock` | duration |
| 8 | `HasAnAppealBeenPreferredForPenaltyOrFine` | duration |
| 9 | `NGRBCPrincipleForSettlement` | duration |
| 10 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutionsForSettlement` | duration |
| 11 | `AmountOfSettlement` | duration |
| 12 | `BriefOfTheMonetaryCaseForSettlementExplanatoryTextBlock` | duration |
| 13 | `HasAnAppealBeenPreferredForSettlement` | duration |
| 14 | `NGRBCPrincipleForCompoundingFee` | duration |
| 15 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutionsForCompoundingFee` | duration |
| 16 | `AmountOfCompoundingFee` | duration |
| 17 | `BriefOfTheMonetaryCaseForCompoundingFeeExplanatoryTextBlock` | duration |
| 18 | `HasAnAppealBeenPreferredForCompoundingFee` | duration |
| 19 | `NGRBCPrincipleForImprisonment` | duration |
| 20 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutionsForImprisonment` | duration |
| 21 | `BriefOfTheMonetaryCaseForImprisonmentExplanatoryTextBlock` | duration |
| 22 | `HasAnAppealBeenPreferredForImprisonment` | duration |
| 23 | `NGRBCPrincipleForPunishment` | duration |
| 24 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutionsForPunishment` | duration |
| 25 | `BriefOfTheMonetaryCaseForPunishmentExplanatoryTextBlock` | duration |
| 26 | `HasAnAppealBeenPreferredForPunishment` | duration |
| 27 | `DetailsOfTheCase` | duration |
| 28 | `NameOfTheRegulatoryOrEnforcementAgenciesOrJudicialInstitutions` | duration |
| 29 | `DoesTheEntityHaveAnAntiCorruptionOrAntiBriberyPolicy` | duration |
| 30 | `AntiCorruptionOrAntiBriberyPolicyExplanatoryTextBlock` | duration |
| 31 | `DetailsForTheEntityHaveNotApplicableAnAntiCorruptionOrAntiBriberyPolicyExplanatoryTextBlock` | duration |
| 32 | `WebLinkAtAntiCorruptionOrAntiBriberyPolicyIsPlace` | duration |
| 33 | `NumberOfDirectorsAgainstWhomDisciplinaryActionWasTaken` | duration |
| 34 | `NumberOfKMPsAgainstWhomDisciplinaryActionWasTaken` | duration |
| 35 | `NumberOfEmployeesAgainstWhomDisciplinaryActionWasTaken` | duration |
| 36 | `NumberOfWorkersAgainstWhomDisciplinaryActionWasTaken` | duration |
| 37 | `NumberOfComplaintsReceivedInRelationToIssuesOfConflictOfInterestOfTheDirectors` | duration |
| 38 | `NumberOfComplaintsReceivedInRelationToIssuesOfConflictOfInterestOfTheKMPs` | duration |
| 39 | `RemarksInCaseComplaintsReceivedInRelationToIssuesOfConflictOfInterestOfTheDirectors` | duration |
| 40 | `RemarksInCaseComplaintsReceivedInRelationToIssuesOfConflictOfInterestOfTheKmps` | duration |
| 41 | `DetailsOfAnyCorrectiveActionTakenOrUnderwayOnIssuesRelatedToFinesOrPenaltiesOrActionTakenByRegulatorsOrLawEnforcementAgenciesOrJudicialInstitutionsOnCasesOfCorruptionAndConflictsOfInterestExplanatoryTextBlock` | duration |
| 42 | `AmountOfAccountsPayableDuringTheYear` | duration |
| 43 | `CostOfGoodsOrServicesProcuredDuringTheYear` | duration |
| 44 | `NumberOfDaysOfAccountsPayable` | duration |
| 45 | `AmountOfPurchasesFromTradingHouses` | duration |
| 46 | `AmountOfTotalPurchases` | instant |
| 47 | `PercentageOfPurchasesFromTradingHousesInTotalPurchasesForConcentrationOfPurchases` | instant |
| 48 | `NumberOfTradingHousesWherePurchasesAreMade` | duration |
| 49 | `AmountOfPurchasesFromTopTenTradingHouses` | duration |
| 50 | `AmountOfTotalPurchasesFromTradingHouses` | instant |
| 51 | `PercentageOfPurchasesFromTopTenTradingHousesInTotalPurchasesFromTradingHouses` | instant |
| 52 | `AmountOfSalesToDealersOrDistributors` | duration |
| 53 | `AmountOfTotalSales` | instant |
| 54 | `PercentageOfSalesToDealersOrDistributorsInTotalSales` | instant |
| 55 | `NumberOfDealersOrDistributorsToWhomSalesAreMade` | duration |
| 56 | `AmountOfSalesToTopTenDealersOrDistributors` | duration |
| 57 | `AmountOfTotalSalesToDealersOrDistributors` | instant |
| 58 | `PercentageOfSalesToTopTenDealersOrDistributorsInTotalSalesToDealersOrDistributors` | instant |
| 59 | `AmountOfPurchasesFromRelatedParties` | duration |
| 60 | `AmountOfTotalPurchasesForShareOfRelatedPartyTransactions` | instant |
| 61 | `PercentageOfPurchasesFromRelatedPartiesInTotalPurchasesForShareOfRelatedPartyTransactions` | instant |
| 62 | `AmountOfSalesToRelatedParties` | duration |
| 63 | `AmountOfTotalSalesForShareOfRelatedPartyTransactions` | instant |
| 64 | `PercentageOfSalesToRelatedPartiesInTotalSalesForShareOfRelatedPartyTransactions` | instant |
| 65 | `AmountOfLoansAndAdvancesGivenToRelatedParties` | duration |
| 66 | `AmountOfTotalLoansAndAdvances` | instant |
| 67 | `PercentageOfLoansAndAdvancesGivenToRelatedPartiesInTotalLoansAndAdvances` | instant |
| 68 | `AmountOfInvestmentsInRelatedParties` | duration |
| 69 | `AmountOfTotalInvestments` | instant |
| 70 | `PercentageOfInvestmentsInRelatedPartiesInTotalInvestments` | instant |
| 71 | `TotalNumberOfAwarenessProgrammesHeld` | instant |
| 72 | `TopicsOrPrinciplesCoveredUnderTheTraining` | duration |
| 73 | `PercentageOfValueChainPartnersCoveredUnderTheAwarenessProgrammes` | duration |
| 74 | `DoesTheEntityHaveProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoard` | duration |
| 75 | `DetailsOfTheEntityHaveProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoardExplanatoryTextBlock` | duration |
| 76 | `DetailsOfTheEntityHaveNotApplicableProcessesInPlaceToAvoidOrManageConflictOfInterestsInvolvingMembersOfTheBoardExplanatoryTextBlock` | duration |
| 77 | `NotesPrinciple1ExplanatoryTextBlock` | duration |

---

## Principle 2: Product Lifecycle Sustainability

**Tag Count:** 39

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `PercentageOfRAndD` | duration |
| 2 | `PercentageOfCapex` | duration |
| 3 | `DetailsOfImprovementsInEnvironmentalAndSocialImpactsDueToRAndD` | duration |
| 4 | `DetailsOfImprovementsInEnvironmentalAndSocialImpactsDueToCapex` | duration |
| 5 | `DoesTheEntityHaveProceduresInPlaceForSustainableSourcing` | duration |
| 6 | `PercentageOfInputsWereSourcedSustainably` | duration |
| 7 | `DescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForPlasticsIncludingPackagingExplanatoryTextBlock` | duration |
| 8 | `DescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForEWasteExplanatoryTextBlock` | duration |
| 9 | `DescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForHazardousWasteExplanatoryTextBlock` | duration |
| 10 | `DescribeTheProcessesInPlaceToSafelyReclaimYourProductsForReusingRecyclingAndDisposingAtTheEndOfLifeForOtherWasteExplanatoryTextBlock` | duration |
| 11 | `WhetherExtendedProducerResponsibilityIsApplicableToTheEntitySActivities` | duration |
| 12 | `WhetherTheWasteCollectionPlanIsInLineWithTheExtendedProducerResponsibilityPlanSubmittedToPollutionControlBoards` | duration |
| 13 | `StepsTakenToAddressTheWasteCollectionPlanExplanatoryTextBlock` | duration |
| 14 | `HasTheEntityConductedLifeCyclePerspectiveOrAssessmentsForAnyOfItsProductsOrForItsServices` | duration |
| 15 | `TheEntityHasNotApplicableConductedLifeCyclePerspectiveOrAssessmentsForAnyOfItsProductsOrForItsServicesExplanatoryTextBlock` | duration |
| 16 | `NICCodeOfProductOrServiceOfConductedLifecyclePerspective` | duration |
| 17 | `NameOfProductOrServiceOfConductedLifecyclePerspective` | duration |
| 18 | `PercentageOfTotalTurnoverContributedForConductedLifecyclePerspective` | instant |
| 19 | `BoundaryForWhichTheLifeCyclePerspectiveOrAssessmentWasConducted` | duration |
| 20 | `WhetherConductedByIndependentExternalAgency` | duration |
| 21 | `ResultsCommunicatedInPublicDomain` | duration |
| 22 | `WebLinkOfResultsOfLifeCycleAssessments` | duration |
| 23 | `ActionTakenToMitigateSignificantSocialOrEnvironmentalConcernsLineitems` | duration |
| 24 | `NameOfProductOrService` | duration |
| 25 | `DescriptionOfTheRiskOrConcern` | duration |
| 26 | `ActionTaken` | duration |
| 27 | `RecycledOrReusedInputMaterialUsedInProductionOrProvidingServicesLineitems` | duration |
| 28 | `IndicateInPutMaterial` | duration |
| 29 | `RecycledOrReUsedInPutMaterialToTotalMaterial` | instant |
| 30 | `AmountOfReUsed` | duration |
| 31 | `AmountOfRecycled` | duration |
| 32 | `AmountOfSafelyDisposed` | duration |
| 33 | `NameOfOtherWaste` | duration |
| 34 | `AmountOfReUsed` | duration |
| 35 | `AmountOfRecycled` | duration |
| 36 | `AmountOfSafelyDisposed` | duration |
| 37 | `IndicateProductCategory` | duration |
| 38 | `ReclaimedProductsAndTheirPackagingMaterialsAsPercentageOfTotalProductsSoldInRespectiveCategory` | instant |
| 39 | `NotesPrinciple2ExplanatoryTextBlock` | duration |

---

## Principle 3: Employee Wellbeing

**Tag Count:** 71

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `NumberOfWellBeingOfEmployeesOrWorkers` | duration |
| 2 | `PercentageOfWellBeingOfEmployeesOrWorkers` | duration |
| 3 | `AmountOfCostIncurredOnWellBeingMeasures` | duration |
| 4 | `TotalRevenueOfTheCompany` | instant |
| 5 | `PercentageOfCostIncurredOnWellBeingMeasuresWithRespectToTotalRevenueOfTheCompany` | instant |
| 6 | `NumberOfEmployeesCoveredAsPercentageOfTotalEmployees` | instant |
| 7 | `NumberOfEmployeesCoveredAsPercentageOfTotalWorker` | instant |
| 8 | `DeductedAndDepositedWithTheAuthority` | duration |
| 9 | `NameOfOtherRetirementBenefits` | duration |
| 10 | `NumberOfEmployeesCoveredAsPercentageOfTotalEmployees` | instant |
| 11 | `NumberOfEmployeesCoveredAsPercentageOfTotalWorker` | instant |
| 12 | `DeductedAndDepositedWithTheAuthority` | duration |
| 13 | `AreThePremisesOrOfficesOfTheEntityAccessibleToDifferentlyAbledEmployeesAndWorkers` | duration |
| 14 | `ThePremisesOrOfficesOfTheEntityAccessibleToDifferentlyAbledEmployeesAndWorkersAreNotApplicableExplanatoryTextBlock` | duration |
| 15 | `WhetherAnyStepsAreBeingTakenByTheEntityIfThePremisesOrOfficesOfTheEntityNotAccessibleToDifferentlyAbledEmployeesAndWorkersExplanatoryTextBlock` | duration |
| 16 | `DoesTheEntityHaveAnEqualOpportunityPolicyAsPerTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 17 | `WebLinkOfEqualOppertunityPolicyTextBlock` | duration |
| 18 | `TheEntityHasNotApplicableAnEqualOpportunityPolicyAsPerTheRightsOfPersonsWithDisabilitiesAct2016ExplanatoryTextBlock` | duration |
| 19 | `ReturnToWorkRatePermanentEmployeesThatTookParentalLeave` | duration |
| 20 | `ReturnToWorkRatePermanentWorkersThatTookParentalLeave` | duration |
| 21 | `RetentionRatesPermanentEmployeesThatTookParentalLeave` | duration |
| 22 | `RetentionRatesPermanentWorkersThatTookParentalLeave` | duration |
| 23 | `IsThereAMechanismAvailableToReceiveAndRedressGrievancesForTheFollowingCategoriesOfEmployeesAndWorker` | duration |
| 24 | `IsThereAMechanismAvailableToReceiveAndRedressGrievancesForPermanentWorkers` | duration |
| 25 | `DetailsOfMechanismAvailableToReceiveAndRedressGrievancesForPermanentWorkersExplanatoryTextBlock` | duration |
| 26 | `IsThereAMechanismAvailableToReceiveAndRedressGrievancesForOtherThanPermanentWorkers` | duration |
| 27 | `DetailsOfMechanismAvailableToReceiveAndRedressGrievancesForOtherThanPermanentWorkersExplanatoryTextBlock` | duration |
| 28 | `IsThereAMechanismAvailableToReceiveAndRedressGrievancesForPermanentEmployees` | duration |
| 29 | `DetailsOfMechanismAvailableToReceiveAndRedressGrievancesForPermanentEmployeesExplanatoryTextBlock` | duration |
| 30 | `IsThereAMechanismAvailableToReceiveAndRedressGrievancesForOtherThanPermanentEmployees` | duration |
| 31 | `DetailsOfMechanismAvailableToReceiveAndRedressGrievancesForOtherThanPermanentEmployeesExplanatoryTextBlock` | duration |
| 32 | `TotalNumberOfEmployeesOrWorkersForMembership` | instant |
| 33 | `NumberOfEmployeesOrWorkersArePartOfAssociationsOrUnion` | duration |
| 34 | `PercentageOfEmployeesOrWorkersArePartOfAssociationsOrUnionOfTotalNumberOfEmployee` | instant |
| 35 | `NumberOfTrainedEmployeesOrWorkers` | duration |
| 36 | `PercentageOfTrainedEmployeesOrWorkers` | duration |
| 37 | `TotalNumberOfEmployeesOrWorkersForPerformanceAndCareerDevelopment` | instant |
| 38 | `NumberOfEmployeesOrWorkerForPerformanceAndCareerDevelopment` | duration |
| 39 | `PercentageOfEmployeesOrWorkerForPerformanceAndCareerDevelopment` | duration |
| 40 | `WhetherAnOccupationalHealthAndSafetyManagementSystemHasBeenImplementedByTheEntity` | duration |
| 41 | `DetailsOfOccupationalHealthAndSafetyManagementSystemExplanatoryTextBlock` | duration |
| 42 | `AnOccupationalHealthAndSafetyManagementSystemHasBeenNotApplicableToTheEntityExplanatoryTextBlock` | duration |
| 43 | `DesclosureOfTheProcessesUsedToIdentifyWorkRelatedHazardsAndAssessRisksOnARoutineAndNonRoutineBasisByTheEntityExplanatoryTextBlock` | duration |
| 44 | `WhetherYouHaveProcessesForWorkersToReportTheWorkRelatedHazardsAndToRemoveThemselvesFromSuchRisks` | duration |
| 45 | `ProcessesForWorkersToReportTheWorkRelatedHazardsAndToRemoveThemselvesFromSuchRisksIsNotApplicableExplanatoryTextBlock` | duration |
| 46 | `DoTheEmployeesOrWorkerOfTheEntityHaveAccessToNonOccupationalMedicalAndHealthcareServices` | duration |
| 47 | `DetailsIfTheEmployeesOrWorkerOfTheEntityHaveAccessToNonOccupationalMedicalAndHealthcareServicesIsNotApplicableExplanatoryTextBlock` | duration |
| 48 | `LostTimeInjuryFrequencyRatePerOneMillionPersonHoursWorked` | duration |
| 49 | `TotalRecordableWorkRelatedInjuries` | instant |
| 50 | `NumberOfFatalities` | duration |
| 51 | `HighConsequenceWorkRelatedInjuryOrIllHealthExcludingFatalities` | duration |
| 52 | `DescribeTheMeasuresTakenByTheEntityToEnsureASafeAndHealthyWorkPlaceExplanatoryTextBlock` | duration |
| 53 | `NumberOfComplaintsFiledDuringTheYear` | duration |
| 54 | `NumberOfComplaintsPendingResolutionAtTheEndOfYear` | duration |
| 55 | `RemarksforComplaintsExplanatoryTextBlock` | duration |
| 56 | `PercentageOfHealthAndSafetyPracticesOfYourPlantsAndOfficesThatWereAssessedP3` | duration |
| 57 | `PercentageOfWorkingConditionsOfYourPlantsAndOfficesThatWereAssessedP3` | duration |
| 58 | `DetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOfYourPlantsAndOfficesThatWereAssessedExplanatoryTextBlock` | duration |
| 59 | `DoesTheEntityExtendAnyLifeInsuranceOrAnyCompensatoryPackageInTheEventOfDeathOfEmployees` | duration |
| 60 | `DoesTheEntityExtendAnyLifeInsuranceOrAnyCompensatoryPackageInTheEventOfDeathOfWorkers` | duration |
| 61 | `DetailsOfMeasuresUndertakenByTheEntityToEnsureThatStatutoryDuesHaveBeenDeductedAndDepositedByTheValueChainPartnersExplanatoryTextBlock` | duration |
| 62 | `TotalNumberOfAffectedEmployees` | instant |
| 63 | `TotalNumberOfAffectedWorkers` | instant |
| 64 | `NumberOfEmployeesOrWhoseFamilyMembersRehabilitatedAndPlacedInSuitableEmployment` | duration |
| 65 | `NumberOfWorkersOrWhoseFamilyMembersRehabilitatedAndPlacedInSuitableEmployment` | duration |
| 66 | `DoesTheEntityProvideTransitionAssistanceProgramsToFacilitateContinuedEmployabilityAndTheManagementOfCareerEndingsResultingFromRetirementOrTerminationOfEmployment` | duration |
| 67 | `TheEntityHasNotApplicableTransitionAssistanceProgramsToFacilitateContinuedEmployabilityAndTheManagementOfCareerEndingsResultingFromRetirementOrTerminationOfEmploymentExplanatoryTextBlock` | duration |
| 68 | `PercentageOfHealthAndSafetyPracticesOfValueChainPartnersP3` | duration |
| 69 | `PercentageOfWorkingConditionsOfValueChainPartnersP3` | duration |
| 70 | `DetailsOfAnyCorrectiveActionTakenOrUnderwayToAddressSafetyRelatedIncidentsOnAssessmentOfValueChainPartnersExplanatoryTextBlock` | duration |
| 71 | `NotesPrinciple3ExplanatoryTextBlock` | duration |

---

## Principle 4: Stakeholder Engagement

**Tag Count:** 13

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `DescribeTheProcessesForIdentifyingKeyStakeholderGroupsOfTheEntityExplanatoryTextBlock` | duration |
| 2 | `StakeholderGroup` | duration |
| 3 | `WhetherIdentifiedAsVulnerableAndMarginalizedGroup` | duration |
| 4 | `ChannelsOfCommunication` | duration |
| 5 | `DetailsOfOtherChannelsOfCommunication` | duration |
| 6 | `FrequencyOfEngagement` | duration |
| 7 | `DetailsOfOtherFrequencyOfEngagement` | duration |
| 8 | `PurposeAndScopeOfEngagementIncludingKeyTopicsAndConcernsRaisedDuringSuchEngagement` | duration |
| 9 | `ProvideTheProcessesForConsultationBetweenStakeholdersAndTheBoardOnEconomicEnvironmentalAndSocialTopicsOrIfConsultationIsDelegatedHowIsFeedbackFromSuchConsultationsProvidedToTheBoardExplanatoryTextBlock` | duration |
| 10 | `WhetherStakeholderConsultationIsUsedToSupportTheIdentificationAndManagementOfEnvironmentalAndSocialTopics` | duration |
| 11 | `DetailsOfInstancesAsToHowTheInputsReceivedFromStakeholdersOnTheseTopicsWereIncorporatedIntoPoliciesAndActivitiesOfTheEntityExplanatoryTextBlock` | duration |
| 12 | `DetailsOfInstancesOfEngagementWithAndActionsTakenToAddressTheConcernsOfVulnerableMarginalizedStakeholderGroupsExplanatoryTextBlock` | duration |
| 13 | `NotesPrinciple4ExplanatoryTextBlock` | duration |

---

## Principle 5: Human Rights

**Tag Count:** 48

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `TotalNumberOfEmployeesOrWorkersForTrainingOnHumanRightsIssues` | instant |
| 2 | `NumberOfEmployeesOrWorkersCoveredForProvidedTrainingOnHumanRightsIssues` | duration |
| 3 | `PercentageOfEmployeesOrWorkersCoveredForProvidedTrainingOnHumanRightsIssues` | duration |
| 4 | `NumberOfEmployeesOrWorkersRelatedToMinimumWages` | duration |
| 5 | `PercentageOfEmployeesOrWorkersRelatedToMinimumWages` | duration |
| 6 | `NumberOfBoardOfDirectorsForRemunerationOrSalaryOrWages` | duration |
| 7 | `NumberOfKeyManagerialPersonnelForRemunerationOrSalaryOrWages` | duration |
| 8 | `NumberOfEmployeesOtherThanBodAndKMPForRemunerationOrSalaryOrWages` | duration |
| 9 | `NumberOfWorkersForRemunerationOrSalaryOrWages` | duration |
| 10 | `MedianOfRemunerationOrSalaryOrWagesOfBoardOfDirectors` | duration |
| 11 | `MedianOfRemunerationOrSalaryOrWagesOfKeyManagerialPersonnel` | duration |
| 12 | `MedianOfRemunerationOrSalaryOrWagesOfEmployeesOtherThanBodAndKMP` | duration |
| 13 | `MedianOfRemunerationOrSalaryOrWagesOfWorkers` | duration |
| 14 | `GrossWagesPaidToFemale` | duration |
| 15 | `TotalWagesPaid` | instant |
| 16 | `PercentageOfGrossWagesPaidToFemaleToTotalWagesPaid` | instant |
| 17 | `DoYouHaveAFocalPointResponsibleForAddressingHumanRightsImpactsOrIssuesCausedOrContributedToByTheBusiness` | duration |
| 18 | `DescribeTheInternalMechanismsInPlaceToRedressGrievancesRelatedToHumanRightsIssuesExplanatoryTextBlock` | duration |
| 19 | `NumberOfComplaintsFiledDuringTheYear` | duration |
| 20 | `NumberOfComplaintsPendingResolutionAtTheEndOfYear` | duration |
| 21 | `RemarksforComplaintsExplanatoryTextBlock` | duration |
| 22 | `TotalComplaintsReportedUnderSexualHarassmentOfWomenAtWorkplace` | instant |
| 23 | `AverageNumberOfFemaleEmployeesOrWorkersAtTheBeginningOfTheYearAndAsAtEndOfTheYear` | instant |
| 24 | `PercentageOfComplaintsInRespectOfNumberOfEmployeesOrWorker` | duration |
| 25 | `ComplaintsOnPOSHUpHeld` | duration |
| 26 | `MechanismsToPreventAdverseConsequencesToTheComplainantInDiscriminationAndHarassmentCasesExplanatoryTextBlock` | duration |
| 27 | `DoHumanRightsRequirementsFormPartOfYourBusinessAgreementsAndContracts` | duration |
| 28 | `HumanRightsRequirementsFormPartOfYourBusinessAgreementsAndContractsIsNotApplicableExplanatoryTextBlock` | duration |
| 29 | `PercentageOfChildLabourOfYourPlantsAndOfficesThatWereAssessedP5` | duration |
| 30 | `PercentageOfForcedLabourOrInvoluntaryLabourOfYourPlantsAndOfficesThatWereAssessedP5` | duration |
| 31 | `PercentageOfSexualHarassmentOfYourPlantsAndOfficesThatWereAssessedP5` | duration |
| 32 | `PercentageOfDiscriminationAtWorkPlaceOfYourPlantsAndOfficesThatWereAssessedP5` | duration |
| 33 | `PercentageOfWagesOfYourPlantsAndOfficesThatWereAssessedP5` | duration |
| 34 | `NameOfOtherAssessmentsOfPlantAndOffice` | duration |
| 35 | `PercentageOfOtherAssessmentsOfPlantAndOffice` | duration |
| 36 | `DetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfPlantAndOfficeExplanatoryTextBlock` | duration |
| 37 | `DetailsOfABusinessProcessBeingModifiedOrIntroducedAsAResultOfAddressingHumanRightsGrievancesOrComplaintsExplanatoryTextBlock` | duration |
| 38 | `DetailsOfTheScopeAndCoverageOfAnyHumanRightsDueDiligenceConductedExplanatoryTextBlock` | duration |
| 39 | `IsThePremiseOrOfficeOfTheEntityAccessibleToDifferentlyAbledVisitorsAsPerTheRequirementsOfTheRightsOfPersonsWithDisabilitiesAct2016` | duration |
| 40 | `PercentageOfSexualHarassmentOfValueChainPartnersP5` | duration |
| 41 | `PercentageOfDiscriminationAtWorkPlaceOfValueChainPartnersP5` | duration |
| 42 | `PercentageOfChildLabourOfValueChainPartnersP5` | duration |
| 43 | `PercentageOfForcedLabourOrInvoluntaryLabourOfValueChainPartnersP5` | duration |
| 44 | `PercentageOfWagesOfValueChainPartnersP5` | duration |
| 45 | `NameOfOtherAssessmentOfValueChainPartner` | duration |
| 46 | `PercentageOfOtherAssessmentOfValueChainPartner` | duration |
| 47 | `DetailsOfAnyCorrectiveActionsTakenOrUnderwayToAddressSignificantRisksOrConcernsArisingFromTheAssessmentsOfValueChainPartnerExplanatoryTextBlock` | duration |
| 48 | `NotesPrinciple5ExplanatoryTextBlock` | duration |

---

## Principle 6: Environmental

**Tag Count:** 168

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `WhetherDetailsOfTotalEnergyConsumptionAndEnergyIntensityApplicableToTheCompany` | instant |
| 2 | `RevenueFromOperations` | duration |
| 3 | `TotalElectricityConsumptionFromRenewableSources` | instant |
| 4 | `TotalFuelConsumptionFromRenewableSources` | instant |
| 5 | `EnergyConsumptionThroughOtherSourcesFromRenewableSources` | duration |
| 6 | `TotalEnergyConsumedFromRenewableSources` | instant |
| 7 | `NameOfOtherParameterOfEnergyConsumptionThroughOtherSourceFromRenewableSources` | duration |
| 8 | `EnergyConsumptionThroughOtherSourcesFromRenewableSources` | duration |
| 9 | `TotalElectricityConsumptionFromNonRenewableSources` | instant |
| 10 | `TotalFuelConsumptionFromNonRenewableSources` | instant |
| 11 | `EnergyConsumptionThroughOtherSourcesFromNonRenewableSources` | duration |
| 12 | `TotalEnergyConsumedFromNonRenewableSources` | instant |
| 13 | `NameOfOtherParameterOfEnergyConsumptionThroughOtherSourceFromNonRenewableSources` | duration |
| 14 | `EnergyConsumptionThroughOtherSourcesFromNonRenewableSources` | duration |
| 15 | `TotalEnergyConsumedFromRenewableAndNonRenewableSources` | instant |
| 16 | `EnergyIntensityPerRupeeOfTurnover` | duration |
| 17 | `EnergyIntensityPerRupeeOfTurnoverAdjustingForPurchasingPowerParity` | duration |
| 18 | `EnergyIntensityInTermOfPhysicalOutput` | duration |
| 19 | `EnergyIntensityTheRelevantMetricMayBeSelectedByTheEntity` | duration |
| 20 | `AnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForEnergyConsumption` | duration |
| 21 | `NameOfTheExternalAgencyIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForEnergyConsumptionExplanatoryTextBlock` | duration |
| 22 | `DoesTheEntityHaveAnySitesOrFacilitiesIdentifiedAsDesignatedConsumersUnderThePerformanceAchieveAndTradeSchemeOfTheGovernmentOfIndia` | duration |
| 23 | `DiscloseWhetherTargetsSetUnderThePatSchemeHaveBeenAchievedInCaseTargetsHaveNotBeenAchievedThenProvideTheRemedialActionTakenExplanatoryTextBlock` | duration |
| 24 | `WaterWithdrawalBySurfaceWater` | duration |
| 25 | `WaterWithdrawalByGroundwater` | duration |
| 26 | `WaterWithdrawalByThirdPartyWater` | duration |
| 27 | `WaterWithdrawalBySeawaterOrDesalinatedWater` | duration |
| 28 | `WaterWithdrawalByOthers` | duration |
| 29 | `TotalVolumeOfWaterWithdrawal` | instant |
| 30 | `TotalVolumeOfWaterConsumption` | instant |
| 31 | `WaterIntensityPerRupeeOfTurnover` | duration |
| 32 | `WaterIntensityPerRupeeOfTurnoverAdjustingForPurchasingPowerParity` | duration |
| 33 | `WaterIntensityInTermOfPhysicalOutput` | duration |
| 34 | `WaterIntensityTheRelevantMetricMayBeSelectedByTheEntity` | duration |
| 35 | `AnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForWaterWithdrawal` | duration |
| 36 | `NameOfTheExternalAgencyInCaseAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForWaterWithdrawalExplanatoryTextBlock` | duration |
| 37 | `WaterDischargeToSurfaceWater` | duration |
| 38 | `WaterDischargeToSurfaceWaterWithOutTreatment` | duration |
| 39 | `WaterDischargeToSurfaceWaterWithTreatment` | duration |
| 40 | `WaterDischargeToGroundwater` | duration |
| 41 | `WaterDischargeToGroundwaterWithOutTreatment` | duration |
| 42 | `WaterDischargeToGroundwaterWithTreatment` | duration |
| 43 | `WaterDischargeToSeawater` | duration |
| 44 | `WaterDischargeToSeawaterWithOutTreatment` | duration |
| 45 | `WaterDischargeToSeawaterWithTreatment` | duration |
| 46 | `WaterDischargeBySentToThirdParties` | duration |
| 47 | `WaterDischargeBySentToThirdPartiesWithoutTreatment` | duration |
| 48 | `WaterDischargeBySentToThirdPartiesWithTreatment` | duration |
| 49 | `WaterDischargeToOthers` | duration |
| 50 | `WaterDischargeToOthersWithoutTreatment` | duration |
| 51 | `WaterDischargeToOthersWithTreatment` | duration |
| 52 | `TotalWaterDischargedInKilolitres` | instant |
| 53 | `WhetherAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForWaterDischarged` | duration |
| 54 | `NameOfTheExternalAgencyThatUndertookIndependentAssessmentOrEvaluationOrAssuranceForWaterDischargedExplanatoryTextBlock` | duration |
| 55 | `HasTheEntityImplementedAMechanismForZeroLiquidDischarge` | duration |
| 56 | `DetailsOfCoverageAndImplementationIfForZeroLiquidDischargeExplanatoryTextBlock` | duration |
| 57 | `AMechanismForZeroLiquidDischargeIsNotApplicableToTheEntityExplanatoryTextBlock` | duration |
| 58 | `WhetherDetailsOfAirEmissionsOtherThanGhgEmissionsByTheEntityIsApplicableToTheCompany` | duration |
| 59 | `NOx` | duration |
| 60 | `SOx` | duration |
| 61 | `ParticulateMatter` | duration |
| 62 | `PersistentOrganicPollutants` | duration |
| 63 | `VolatileOrganicCompounds` | duration |
| 64 | `HazardousAirPollutants` | duration |
| 65 | `NameOfOtherEmissions` | duration |
| 66 | `OtherEmissions` | duration |
| 67 | `IndicateIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForAirEmissionsOtherThanGHGEmissions` | duration |
| 68 | `NameOfTheExternalAgencyIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForAirEmissionsOtherThanGHGEmissionsExplanatoryTextBlock` | duration |
| 69 | `WhetherDetailsOfGreenHouseGasEmissionsAndItsIntensityIsApplicableToTheCompany` | duration |
| 70 | `TotalScope1Emissions` | instant |
| 71 | `TotalScope2Emissions` | instant |
| 72 | `TotalScope1AndScope2EmissionsIntensityPerRupeeOfTurnover` | instant |
| 73 | `TotalScope1AndScope2EmissionsIntensityPerRupeeOfTurnoverAdjustedForPurchasingPowerParity` | instant |
| 74 | `TotalScope1AndScope2EmissionsIntensityInTermOfPhysicalOutput` | instant |
| 75 | `TotalScope1AndScope2EmissionsIntensityTheRelevantMetricMayBeSelectedByTheEntity` | instant |
| 76 | `WhetherAnyIndicateIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForGreenHouseGasEmissions` | duration |
| 77 | `NameOfTheExternalAgencyThatUndertookIndependentAssessmentOrEvaluationOrAssuranceForGreenHouseGasEmissionsExplanatoryTextBlock` | duration |
| 78 | `DoesTheEntityHaveAnyProjectRelatedToReducingGreenHouseGasEmission` | duration |
| 79 | `DetailsOfProjectRelatedToReducingGreenHouseGasEmissionExplanatoryTextBlock` | duration |
| 80 | `ProjectRelatedToReducingGreenHouseGasEmissionIsNotApplicableToTheEntityExplanatoryTextBlock` | duration |
| 81 | `PlasticWaste` | duration |
| 82 | `EWaste` | duration |
| 83 | `BioMedicalWaste` | duration |
| 84 | `ConstructionAndDemolitionWaste` | duration |
| 85 | `BatteryWaste` | duration |
| 86 | `RadioactiveWaste` | duration |
| 87 | `OtherHazardousWaste` | duration |
| 88 | `OtherNonHazardousWasteGenerated` | duration |
| 89 | `TotalWasteGenerated` | instant |
| 90 | `WasteIntensityPerRupeeOfTurnover` | duration |
| 91 | `WasteIntensityPerRupeeOfTurnoverAdjustingForPurchasingPowerParity` | duration |
| 92 | `WasteIntensityInTermOfPhysicalOutput` | duration |
| 93 | `WasteIntensityTheRelevantMetricMayBeSelectedByTheEntity` | duration |
| 94 | `WasteRecoveredThroughRecycled` | duration |
| 95 | `WasteRecoveredThroughReUsed` | duration |
| 96 | `WasteRecoveredThroughOtherRecoveryOperations` | duration |
| 97 | `TotalWasteRecovered` | instant |
| 98 | `WasteDisposedByIncineration` | duration |
| 99 | `WasteDisposedByLandfilling` | duration |
| 100 | `WasteDisposedByOtherDisposalOperations` | duration |
| 101 | `TotalWasteDisposed` | instant |
| 102 | `WhetherAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForWasteManagement` | duration |
| 103 | `NameOfTheExternalAgencyThatUndertookIndependentAssessmentOrEvaluationOrAssuranceRelatedToWasteManagementExplanatoryTextBlock` | duration |
| 104 | `DetailsOfWasteManagementPracticesAdoptedInYourEstablishmentsAndTheStrategyAdoptedByCompanyToReduceUsageOfHazardousAndToxicChemicalsExplanatoryTextBlock` | duration |
| 105 | `LocationOfOperationsOrOffices` | duration |
| 106 | `TypeOfOperations` | duration |
| 107 | `WhetherTheConditionsOfEnvironmentalApprovalOrClearanceAreBeingCompliedWith` | duration |
| 108 | `ReasonsAndCorrectiveActionTakenIfTheConditionsOfEnvironmentalApprovalOrClearanceAreNotBeingCompliedWith` | duration |
| 109 | `NameAndBriefDetailsOfProject` | duration |
| 110 | `EIANotificationNumber` | duration |
| 111 | `DateOfEnvironmentalImpactAssessments` | duration |
| 112 | `WhetherConductedByIndependentExternalAgencyP6` | duration |
| 113 | `ResultsCommunicatedInPublicDomainP6` | duration |
| 114 | `WebLinkOfResultsOfLifeCycleAssessmentsP6` | duration |
| 115 | `IsTheEntityCompliantWithTheApplicableEnvironmentalLaw` | duration |
| 116 | `TheEntityHasNotApplicableEnvironmentalLawExplanatoryTextBlock` | duration |
| 117 | `NameOrDetailsOfTheLawOrRegulationOrGuidelinesWhichWasNotCompliedWith` | duration |
| 118 | `ProvideDetailsOfTheNonCompliance` | duration |
| 119 | `AnyFinesOrPenaltiesOrActionTakenByRegulatoryAgenciesSuchAsPollutionControlBoardsOrByCourts` | duration |
| 120 | `CorrectiveActionTakenForNonCompliance` | duration |
| 121 | `NameOfTheArea` | duration |
| 122 | `NatureOfOperations` | duration |
| 123 | `WaterWithdrawalBySurfaceWaterPerArea` | duration |
| 124 | `WaterWithdrawalByGroundwaterPerArea` | duration |
| 125 | `WaterWithdrawalByThirdPartyWaterPerArea` | duration |
| 126 | `WaterWithdrawalBySeawaterOrDesalinatedWaterPerArea` | duration |
| 127 | `WaterWithdrawalByOthersPerArea` | duration |
| 128 | `TotalVolumeOfWaterWithdrawalPerArea` | instant |
| 129 | `TotalVolumeOfWaterConsumptionPerArea` | instant |
| 130 | `WaterIntensityPerRupeeOfTurnoverPerArea` | duration |
| 131 | `WasteIntensityTheRelevantMetricMayBeSelectedByTheEntityPerArea` | duration |
| 132 | `WaterDischargeToSurfaceWaterPerArea` | duration |
| 133 | `WaterDischargeToSurfaceWaterWithOutTreatmentPerArea` | duration |
| 134 | `WaterDischargeToSurfaceWaterWithTreatmentPerArea` | duration |
| 135 | `WaterDischargeToGroundwaterPerArea` | duration |
| 136 | `WaterDischargeToGroundwaterWithOutTreatmentPerArea` | duration |
| 137 | `WaterDischargeToGroundwaterWithTreatmentPerArea` | duration |
| 138 | `WaterDischargeToSeawaterPerArea` | duration |
| 139 | `WaterDischargeToSeawaterWithOutTreatmentPerArea` | duration |
| 140 | `WaterDischargeToSeawaterWithTreatmentPerArea` | duration |
| 141 | `WaterDischargeBySentToThirdPartiesPerArea` | duration |
| 142 | `WaterDischargeBySentToThirdPartiesWithoutTreatmentPerArea` | duration |
| 143 | `WaterDischargeBySentToThirdPartiesWithTreatmentPerArea` | duration |
| 144 | `WaterDischargeToOthersPerArea` | duration |
| 145 | `WaterDischargeToOthersWithoutTreatmentPerArea` | duration |
| 146 | `WaterDischargeToOthersWithTreatmentPerArea` | duration |
| 147 | `TotalWaterDischargedInKilolitresPerArea` | instant |
| 148 | `IndicateIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForAreasOfWaterStress` | duration |
| 149 | `NameOfTheExternalAgencyIfAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForAreasOfWaterStressExplanatoryTextBlock` | duration |
| 150 | `WhetherTotalScope3EmissionsAndItsIntensityIsApplicableToTheCompany` | instant |
| 151 | `TotalScope3Emissions` | instant |
| 152 | `TotalScope3EmissionsPerRupeeOfTurnover` | instant |
| 153 | `TotalScope3EmissionIntensityTheRelevantMetricMayBeSelectedByTheEntity` | instant |
| 154 | `WhetherAnyIndependentAssessmentOrEvaluationOrAssuranceHasBeenCarriedOutByAnExternalAgencyForTotalScope3Emissions` | instant |
| 155 | `NameOfTheExternalAgencyThatUndertookIndependentAssessmentOrEvaluationOrAssuranceForTotalScope3EmissionsExplanatoryTextBlock` | instant |
| 156 | `DetailsOfSignificantDirectAndIndirectImpactOfTheEntityOnBiodiversityInSuchAreasAlongWithPreventionAndRemediationActivitiesExplanatoryTextBlock` | duration |
| 157 | `InitiativeUndertaken` | duration |
| 158 | `WebLinkForDetailsOfInitiativeTakenByEntity` | duration |
| 159 | `OutcomeOfTheInitiative` | duration |
| 160 | `CorrectiveActionTakenForInitiative` | duration |
| 161 | `DoesTheEntityHaveABusinessContinuityAndDisasterManagementPlan` | duration |
| 162 | `TheEntityHasNotApplicableABusinessContinuityAndDisasterManagementPlanExplanatoryTextBlock` | duration |
| 163 | `DisclosureWebLinkOfEntityAtWhichBusinessContinuityAndDisasterManagementPlanIsPlaced` | duration |
| 164 | `DiscloseAnySignificantAdverseImpactToTheEnvironmentArisingFromTheValueChainOfTheEntityWhatMitigationOrAdaptationMeasuresHaveBeenTakenByTheEntityInThisRegardExplanatoryTextBlock` | duration |
| 165 | `PercentageOfValueChainPartnersByValueOfBusinessDoneWithSuchPartnersThatWereAssessedForEnvironmentalImpacts` | duration |
| 166 | `NumberOfGreenCreditsHaveBeenGeneratedOrProcuredByTheListedEntity` | duration |
| 167 | `NumberOfGreenCreditsHaveBeenGeneratedOrProcuredByTheTopTenValueChainPartners` | duration |
| 168 | `NotesPrinciple6ExplanatoryTextBlock` | duration |

---

## Principle 7: Public Policy

**Tag Count:** 12

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `NumberOfAffiliationsWithTradeAndIndustryChambersOrAssociations` | duration |
| 2 | `NameOfTheTradeAndIndustryChambersOrAssociations` | duration |
| 3 | `ReachOfTradeAndIndustryChambersOrAssociations` | duration |
| 4 | `NameOfAuthority` | duration |
| 5 | `BriefOfAnyIssuesRelatedToAntiCompetitiveConductByTheEntity` | duration |
| 6 | `CorrectiveActionTakenForAnyIssuesRelatedToAntiCompetitiveConductByTheEntity` | duration |
| 7 | `PublicPolicyAdvocated` | duration |
| 8 | `MethodResortedForSuchAdvocacy` | duration |
| 9 | `WhetherInformationAvailableInPublicDomain` | duration |
| 10 | `FrequencyOfReviewByBoard` | duration |
| 11 | `WebLinkPublicPolicyPositionAdvocated` | duration |
| 12 | `NotesPrinciple7ExplanatoryTextBlock` | duration |

---

## Principle 8: Inclusive Growth

**Tag Count:** 43

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `DetailsOfSocialImpactAssessmentsOfProjectsUndertakenByTheEntityBasedOnApplicableLawsLineitems` | duration |
| 2 | `NameAndBriefDetailsOfProjectSIA` | duration |
| 3 | `SIANotificationNumber` | duration |
| 4 | `DateOfNotification` | duration |
| 5 | `WhetherConductedByIndependentExternalAgencyForSIA` | duration |
| 6 | `ResultsCommunicatedInPublicDomainOfSIA` | duration |
| 7 | `WebLinkOfSIAOfProjects` | duration |
| 8 | `DetailsOfProjectsForWhichOngoingRehabilitationAndResettlementIsBeingUndertakenByEntitylineItems` | duration |
| 9 | `NameOfProjectForWhichRehabilitationAndResettlementIsOnGoing` | duration |
| 10 | `StateOfProject` | duration |
| 11 | `DistrictOfProject` | duration |
| 12 | `NumberOfProjectAffectedFamilies` | duration |
| 13 | `PercentageOfPAFsCoveredByRehabilitationAndResettlement` | duration |
| 14 | `AmountsPaidToPAFs` | duration |
| 15 | `DescribeTheMechanismsToReceiveAndRedressGrievancesOfTheCommunityExplanatoryTextBlock` | duration |
| 16 | `PercentageOfDirectlySourcedFromMSMEsOrSmallProducers` | duration |
| 17 | `PercentageOfSourcedDirectlyFromWithinTheDistrictAndNeighbouringDistricts` | duration |
| 18 | `DiscloseWagesPaidToPersonsEmployed` | duration |
| 19 | `TotalWageCost` | instant |
| 20 | `PercentageOfJobCreation` | duration |
| 21 | `DetailsOfActionsTakenToMitigateAnyNegativeSocialImpactsIdentifiedInTheSocialImpactAssessmentsLineitems` | duration |
| 22 | `DetailsOfNegativeSocialImpactIdentified` | duration |
| 23 | `CorrectiveActionTakenForNegativeSocialImpactIdentified` | duration |
| 24 | `DetailsOfCSRProjectsUndertakenInDesignatedAspirationalDistrictsAsIdentifiedByGovernmentBodiesLineitems` | duration |
| 25 | `StateOfCSRProjectsUndertaken` | duration |
| 26 | `AspirationalDistrictOfCSRProjectsUndertaken` | duration |
| 27 | `AmountSpentForCSRProjectsUndertaken` | duration |
| 28 | `DoYouHaveAPreferentialProcurementPolicyWhereYouGivePreferenceToPurchaseFromSuppliersComprisingMarginalizedOrVulnerableGroups` | duration |
| 29 | `TheEntityHasNotApplicableAPreferentialProcurementPolicyExplanatoryTextBlock` | duration |
| 30 | `FromWhichMarginalizedOrVulnerableGroupsDoYouProcure` | duration |
| 31 | `WhatPercentageOfTotalProcurementByValueDoesItConstitute` | instant |
| 32 | `IntellectualPropertyBasedOnTraditionalKnowledge` | duration |
| 33 | `OwnedOrAcquired` | duration |
| 34 | `BenefitShared` | duration |
| 35 | `BasisOfCalculatingBenefitShare` | duration |
| 36 | `NameOfAuthorityForIntellectualPropertyRelatedDisputes` | duration |
| 37 | `BriefOfTheCaseForIntellectualPropertyRelatedDisputes` | duration |
| 38 | `CorrectiveActionTakenForIntellectualPropertyRelatedDisputes` | duration |
| 39 | `DetailsOfBeneficiariesOfCSRProjectsLineitems` | duration |
| 40 | `CSRProject` | duration |
| 41 | `NumberOfPersonsBenefittedFromCSRProjects` | duration |
| 42 | `PercentageOfBeneficiariesFromVulnerableAndMarginalizedGroups` | duration |
| 43 | `NotesPrinciple8ExplanatoryTextBlock` | duration |

---

## Principle 9: Customer Value

**Tag Count:** 27

| # | Tag Name | Suggested Period |
|---|----------|------------------|
| 1 | `DescribeTheMechanismsInPlaceToReceiveAndRespondToConsumerComplaintsAndFeedbackExplanatoryTextBlock` | duration |
| 2 | `EnvironmentalAndSocialParametersRelevantToTheProductAsAPercentageToTotalTurnover` | instant |
| 3 | `SafeAndResponsibleUsageAsAPercentageToTotalTurnover` | instant |
| 4 | `RecyclingAndOrSafeDisposalAsAPercentageToTotalTurnover` | instant |
| 5 | `ConsumerComplaintsReceivedDuringTheYear` | duration |
| 6 | `ConsumerComplaintsPendingResolutionAtEndOfYear` | instant |
| 7 | `RemarkForConsumerComplaints` | duration |
| 8 | `NumberOfVoluntaryRecalls` | duration |
| 9 | `NumberOfForcedRecalls` | duration |
| 10 | `ReasonsForVoluntaryRecall` | duration |
| 11 | `ReasonsForForcedRecall` | duration |
| 12 | `DoesTheEntityHaveAFrameworkOrPolicyOnCyberSecurityAndRisksRelatedToDataPrivacy` | duration |
| 13 | `WebLinkOfThePolicyOnCyberSecurityAndRisksRelatedToDataPrivacy` | duration |
| 14 | `TheEntityHasNotApplicableAFrameworkOrPolicyOnCyberSecurityAndRisksRelatedToDataPrivacyExplanatoryTextBlock` | duration |
| 15 | `DetailsOfAnyCorrectiveActionsTakenOrUnderwayOnIssuesRelatingToAdvertisingAndDeliveryOfEssentialServicesOrCyberSecurityAndDataPrivacyOrRecallsOrPenaltyOrActionTakenByRegulatoryAuthoritiesOnSafetyOfProductsOrServicesExplanatoryTextBlock` | duration |
| 16 | `NumberOfInstancesOfDataBreachesAlongWithImpact` | duration |
| 17 | `PercentageOfDataBreachesInvolvingPersonallyIdentifiableInformationOfCustomers` | duration |
| 18 | `DetailsOfImpactOfDataBreachesExplanatoryTextBlock` | duration |
| 19 | `WeblinkWhereInformationOnProductsAndServicesOfTheEntityCanBeAccessedExplanatoryTextBlock` | duration |
| 20 | `StepsTakenToInformAndEducateConsumersAboutSafeAndResponsibleUsageOfProductsAndOrServicesExplanatoryTextBlock` | duration |
| 21 | `MechanismsInPlaceToInformConsumersOfAnyRiskOfDisruptionOrDiscontinuationOfEssentialServicesExplanatoryTextBlock` | duration |
| 22 | `DoesTheEntityDisplayProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLaws` | duration |
| 23 | `TheEntityHasNotApplicableProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLawsExplanatoryTextBlock` | duration |
| 24 | `DetailsOfProductInformationOnTheProductOverAndAboveWhatIsMandatedAsPerLocalLawsExplanatoryTextBlock` | duration |
| 25 | `DidYourEntityCarryOutAnySurveyWithRegardToConsumerSatisfactionRelatingToTheMajorProductsOrServicesOfTheEntitySignificantLocationsOfOperationOfTheEntityOrTheEntityAsAWhole` | duration |
| 26 | `TheEntityHasNotApplicableCarryOutAnySurveyWithRegardToConsumerSatisfactionRelatingToTheMajorProductsOrServicesExplanatoryTextBlock` | duration |
| 27 | `NotesPrinciple9ExplanatoryTextBlock` | duration |

---

## Usage Examples

### Example 1: Section A - Company Details

```json
{
  "entity": {"cin": "L12345MH2000PLC123456", "name": "ABC Limited"},
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    {"tag": "CorporateIdentityNumber", "value": "L12345MH2000PLC123456", "period": "duration"},
    {"tag": "NameOfTheCompany", "value": "ABC Limited", "period": "instant"},
    {"tag": "DateOfIncorporation", "value": "2000-01-15", "period": "duration"},
    {"tag": "AddressOfRegisteredOfficeOfCompany", "value": "123 Business Park, Mumbai", "period": "duration"},
    {"tag": "EMailOfTheCompany", "value": "info@abc.com", "period": "duration"},
    {"tag": "WebsiteOfCompany", "value": "www.abc.com", "period": "duration"},
    {"tag": "DateOfStartOfFinancialYear", "value": "2023-04-01", "period": "duration"},
    {"tag": "DateOfEndOfFinancialYear", "value": "2024-03-31", "period": "duration"}
  ],
  "options": {"sections": ["section_a"]}
}
```

### Example 2: Principle 6 - Environmental Data

```json
{
  "entity": {"cin": "L12345MH2000PLC123456", "name": "ABC Limited"},
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    {"tag": "TotalEnergyConsumedFromRenewableSources", "value": "50000", "period": "instant", "unit": "GJ", "decimals": "0"},
    {"tag": "TotalEnergyConsumedFromNonRenewableSources", "value": "120000", "period": "instant", "unit": "GJ", "decimals": "0"},
    {"tag": "TotalVolumeOfWaterWithdrawal", "value": "5000", "period": "instant", "unit": "KL", "decimals": "0"},
    {"tag": "TotalScope1Emissions", "value": "1500", "period": "instant", "unit": "tCO2e", "decimals": "2"},
    {"tag": "TotalScope2Emissions", "value": "2500", "period": "instant", "unit": "tCO2e", "decimals": "2"}
  ],
  "options": {"sections": ["principle_6"]}
}
```

### Example 3: Principle 3 - Employee Data

```json
{
  "entity": {"cin": "L12345MH2000PLC123456", "name": "ABC Limited"},
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    {"tag": "TotalNumberOfEmployeesOrWorkersForMembership", "value": "600", "period": "instant", "decimals": "0"},
    {"tag": "NumberOfEmployeesOrWorkersArePartOfAssociationsOrUnion", "value": "450", "period": "duration", "decimals": "0"},
    {"tag": "NumberOfTrainedEmployeesOrWorkers", "value": "550", "period": "duration", "decimals": "0"},
    {"tag": "ReturnToWorkRatePermanentEmployeesThatTookParentalLeave", "value": "95.5", "period": "duration", "decimals": "2"}
  ],
  "options": {"sections": ["principle_3"]}
}
```

---

## Form Field Mapping Guidance

When building your form, map fields as follows:

| Form Field Type | XBRL Tag Pattern | Input Type |
|-----------------|------------------|------------|
| Company Name | `NameOf*`, `*Company` | Text input |
| Dates | `DateOf*`, `*Date` | Date picker |
| Yes/No Questions | `Whether*`, `Does*`, `Is*`, `Has*` | Checkbox/Toggle |
| Numeric Values | `Total*`, `Number*`, `Amount*` | Number input |
| Percentages | `Percentage*`, `*Percent*` | Number input (0-100) |
| Descriptions | `*Description*`, `*Details*`, `*Remarks*` | Textarea |
| Text Blocks | `*TextBlock`, `*Explanatory*` | Rich text editor |
| Web Links | `*WebLink*`, `*Url*` | URL input |

---

## Validation Rules

1. **Required Fields:** CIN, Company Name, Financial Year dates are mandatory
2. **Date Format:** Use ISO format (YYYY-MM-DD)
3. **Numbers:** Use decimals for monetary values, integers for counts
4. **Boolean:** Use `true`/`false` (not "Yes"/"No" strings)
5. **Percentages:** Provide as decimal number (25.5, not "25.5%")
6. **Monetary Values:** Require unit (typically "INR")
7. **Empty Values:** Use empty string "" for optional fields with no data

---

## Common Units

| Unit | Description | Used For |
|------|-------------|----------|
| INR | Indian Rupees | Monetary values |
| GJ | Gigajoules | Energy consumption |
| KL | Kilolitres | Water consumption |
| tCO2e | Tonnes of CO2 equivalent | GHG emissions |
| MT | Metric Tonnes | Waste, materials |
| pure | Dimensionless | Ratios, counts |

---

## Notes for Developers

1. **Tag Names are Case-Sensitive** - Use exact spelling from this document
2. **Namespace Prefix** - All tags use `in-capmkt:` prefix (added automatically)
3. **Dimensional Data** - Some tags require dimension members (employee categories, etc.)
4. **Context IDs** - Generated automatically based on period and dimensions
5. **Validation** - Use `templates/api_request_schema.json` for JSON validation

---

## File References

- **Complete Tag Mapping:** `sectional_generator/section_tag_mapping.json`
- **API Request Schema:** `templates/api_request_schema.json`
- **API Request Template:** `templates/api_request_template.json`
- **Taxonomy Schema:** `Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt.xsd`

---

## Support

For issues or questions:
1. Check tag names in `section_tag_mapping.json`
2. Validate JSON against `api_request_schema.json`
3. Use `brsr_minimal_template.json` for quick testing
