#ifndef CASE_H
#define CASE_H

#include <string>
#include <vector>
#include "Detective.h"
#include "Suspect.h"
#include "Evidence.h"
using namespace std;

// ============================================================
// Case class — Composition
// Links Detective, Suspects, and Evidence together
// ============================================================
class Case {
private:
    int caseId;                    // Unique case number
    string title;                  // Case title
    string crimeType;              // e.g. Murder, Robbery
    string date;                   // Date of crime
    string status;                 // Open / Closed / Under Investigation
    Detective* assignedDetective;  // Pointer to assigned detective (composition)
    vector<Suspect*> suspects;     // List of suspects (composition)
    vector<Evidence*> evidences;   // List of evidence (composition)

public:
    // Constructor
    Case(int caseId, string title, string crimeType, string date, string status);

    // Getters
    int getCaseId();
    string getTitle();
    string getStatus(); 
    string getCrimeType() { return crimeType; }
    string getDate()      { return date; }

    // Setter
    void setStatus(string newStatus);

    // Assign detective to this case
    void assignDetective(Detective* d);

    // Add suspect to this case
    void addSuspect(Suspect* s);

    // Add evidence to this case
    void addEvidence(Evidence* e);

    // Display full case report
    void displayReport();
};

#endif
