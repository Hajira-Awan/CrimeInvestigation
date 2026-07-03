#include <iostream>
#include "Menu.h"
#include "InvestigationSystem.h"
using namespace std;

// ============================================================
// MAIN FUNCTION — Entry Point of the Program
// ============================================================
int main() {
    InvestigationSystem system;  // Create the master system object
    int choice;

    cout << "\n  ===========================================" << endl;
    cout << "        CRIME INVESTIGATION SYSTEM           " << endl;
    cout << "  ===========================================" << endl;

    do {
        printHeader("MAIN MENU");
        cout << "  1. Case Management\n"
             << "  2. Personnel Management (Detectives & Experts)\n"
             << "  3. Suspect Management\n"
             << "  4. Evidence Management\n"
             << "  0. Exit\n"
             << "  Enter choice: ";
        cin >> choice;

        switch (choice) {
            case 1: caseMenu(system); break;
            case 2: personnelMenu(system); break;
            case 3: suspectMenu(system); break;
            case 4: evidenceMenu(system); break;
            case 0:
                cout << "\n  Exiting system. Stay safe!\n\n";
                break;
            default:
                cout << "  Invalid choice. Try again.\n";
        }
    } while (choice != 0);

    return 0;
}
