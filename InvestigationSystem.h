#ifndef INVESTIGATIONSYSTEM_H
#define INVESTIGATIONSYSTEM_H

#include <vector>
#include <limits>
#include "Case.h"
#include "Detective.h"
#include "ForensicExpert.h"
#include "Suspect.h"
#include "Evidence.h"
using namespace std;

// ============================================================
// InvestigationSystem — Master Manager Class
// Composition: contains all lists of objects
// ============================================================
class InvestigationSystem {
private:
    // All data lists (Composition)
    vector<Case*> cases;
    vector<Detective*> detectives;
    vector<ForensicExpert*> experts;
    vector<Suspect*> suspects;
    vector<Evidence*> evidences;

    // Auto-incrementing ID counters
    int caseCounter     = 1;
    int detectiveCounter= 1;
    int expertCounter   = 1;
    int suspectCounter  = 1;
    int evidenceCounter = 1;

    // Private helper functions
    void clearInput();
    Case*      findCase(int id);
    Detective* findDetective(int id);
    Suspect*   findSuspect(int id);
    Evidence*  findEvidence(int id);

public:
    // Case management
    void addCase();
    void viewAllCases();
    void viewCaseReport();
    void updateCaseStatus();

    // Detective management
    void addDetective();
    void viewAllDetectives();
    void assignDetectiveToCase();

    // Forensic Expert management
    void addForensicExpert();
    void viewAllExperts();

    // Suspect management
    void addSuspect();
    void viewAllSuspects();
    void linkSuspectToCase();
    void updateSuspectStatus();

    // Evidence management
    void addEvidence();
    void viewAllEvidence();
    void linkEvidenceToCase();

    //data persistence
    void saveData();   // Save all data to file
    void loadData();   // Load all data from file

    // Destructor — frees all heap memory
    ~InvestigationSystem();
};

#endif
