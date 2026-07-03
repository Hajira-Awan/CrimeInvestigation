#include "Menu.h"
#include <iostream>
#include <iomanip>
using namespace std;

// Print a bordered header for menus
void printHeader(string title) {
    cout << "\n+------------------------------------------+" << endl;
    cout << "|  " << left << setw(40) << title << "|" << endl;
    cout << "+------------------------------------------+" << endl;
}

// ---- CASE MANAGEMENT MENU ----
void caseMenu(InvestigationSystem& sys) {
    int choice;
    do {
        printHeader("CASE MANAGEMENT");
        cout << "  1. Add New Case\n"
             << "  2. View All Cases\n"
             << "  3. View Full Case Report\n"
             << "  4. Update Case Status\n"
             << "  5. Assign Detective to Case\n"
             << "  6. Link Suspect to Case\n"
             << "  7. Link Evidence to Case\n"
             << "  0. Back\n"
             << "  Enter choice: ";
        cin >> choice;
        switch (choice) {
            case 1: sys.addCase(); break;
            case 2: sys.viewAllCases(); break;
            case 3: sys.viewCaseReport(); break;
            case 4: sys.updateCaseStatus(); break;
            case 5: sys.assignDetectiveToCase(); break;
            case 6: sys.linkSuspectToCase(); break;
            case 7: sys.linkEvidenceToCase(); break;
            case 0: break;
            default: cout << "  Invalid choice.\n";
        }
    } while (choice != 0);
}

// ---- PERSONNEL MANAGEMENT MENU ----
void personnelMenu(InvestigationSystem& sys) {
    int choice;
    do {
        printHeader("PERSONNEL MANAGEMENT");
        cout << "  1. Add Detective\n"
             << "  2. View All Detectives\n"
             << "  3. Add Forensic Expert\n"
             << "  4. View All Forensic Experts\n"
             << "  0. Back\n"
             << "  Enter choice: ";
        cin >> choice;
        switch (choice) {
            case 1: sys.addDetective(); break;
            case 2: sys.viewAllDetectives(); break;
            case 3: sys.addForensicExpert(); break;
            case 4: sys.viewAllExperts(); break;
            case 0: break;
            default: cout << "  Invalid choice.\n";
        }
    } while (choice != 0);
}

// ---- SUSPECT MANAGEMENT MENU ----
void suspectMenu(InvestigationSystem& sys) {
    int choice;
    do {
        printHeader("SUSPECT MANAGEMENT");
        cout << "  1. Add Suspect\n"
             << "  2. View All Suspects\n"
             << "  3. Update Suspect Status\n"
             << "  0. Back\n"
             << "  Enter choice: ";
        cin >> choice;
        switch (choice) {
            case 1: sys.addSuspect(); break;
            case 2: sys.viewAllSuspects(); break;
            case 3: sys.updateSuspectStatus(); break;
            case 0: break;
            default: cout << "  Invalid choice.\n";
        }
    } while (choice != 0);
}

// ---- EVIDENCE MANAGEMENT MENU ----
void evidenceMenu(InvestigationSystem& sys) {
    int choice;
    do {
        printHeader("EVIDENCE MANAGEMENT");
        cout << "  1. Add Evidence\n"
             << "  2. View All Evidence\n"
             << "  0. Back\n"
             << "  Enter choice: ";
        cin >> choice;
        switch (choice) {
            case 1: sys.addEvidence(); break;
            case 2: sys.viewAllEvidence(); break;
            case 0: break;
            default: cout << "  Invalid choice.\n";
        }
    } while (choice != 0);
}
