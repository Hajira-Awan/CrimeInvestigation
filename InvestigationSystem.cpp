#include "InvestigationSystem.h"
#include <iostream>
#include <fstream>
#include <sstream>
using namespace std;

// ---- PRIVATE HELPERS ----

// Clear input buffer (prevents issues after cin >> int)
void InvestigationSystem::clearInput() {
    cin.clear();
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
}

// Find a case by ID — returns pointer or nullptr
Case* InvestigationSystem::findCase(int id) {
    for (auto c : cases)
        if (c->getCaseId() == id) return c;
    return nullptr;
}

// Find a detective by ID
Detective* InvestigationSystem::findDetective(int id) {
    for (auto d : detectives)
        if (d->getId() == id) return d;
    return nullptr;
}

// Find a suspect by ID
Suspect* InvestigationSystem::findSuspect(int id) {
    for (auto s : suspects)
        if (s->getId() == id) return s;
    return nullptr;
}

// Find evidence by ID
Evidence* InvestigationSystem::findEvidence(int id) {
    for (auto e : evidences)
        if (e->getId() == id) return e;
    return nullptr;
}

// ---- CASE MANAGEMENT ----

void InvestigationSystem::addCase() {
    string title, crimeType, date, status;
    getline(cin, title);
    getline(cin, crimeType);
    getline(cin, date);
    getline(cin, status);
    Case* c = new Case(caseCounter++, title, crimeType, date, status);
    cases.push_back(c);
}

void InvestigationSystem::viewAllCases() {
    if (cases.empty()) { cout << "EMPTY\n"; return; }
    for (auto c : cases)
        cout << "ID: " << c->getCaseId()
             << " | Title: " << c->getTitle()
             << " | Crime: " << c->getCrimeType()
             << " | Status: " << c->getStatus() << "\n";
}

void InvestigationSystem::viewCaseReport() {
    viewAllCases();
    if (cases.empty()) return;
    int id;
    cout << "\n  Enter Case ID to view full report: "; cin >> id;
    Case* c = findCase(id);
    if (c) c->displayReport();
    else cout << "  Case not found.\n";
}

void InvestigationSystem::updateCaseStatus() {
    if (cases.empty()) return;
    int id; string newStatus;
    cin >> id;
    cin.ignore();
    getline(cin, newStatus);
    Case* c = findCase(id);
    if (c) c->setStatus(newStatus);
}

// ---- DETECTIVE MANAGEMENT ----

void InvestigationSystem::addDetective() {
    string name, contact, rank;
    int casesSolved;
    // NO clearInput() here — GUI sends clean input directly
    getline(cin, name);
    getline(cin, contact);
    getline(cin, rank);
    cin >> casesSolved;
    Detective* d = new Detective(detectiveCounter++, name, contact, rank, casesSolved);
    detectives.push_back(d);
}

void InvestigationSystem::viewAllDetectives() {
    if (detectives.empty()) { cout << "EMPTY\n"; return; }
    for (auto d : detectives)
        cout << "ID: " << d->getId()
             << " | Name: " << d->getName()
             << " | Rank: " << d->getRank()
             << " | Cases: " << d->getCasesSolved()
             << " | Contact: " << d->getContact() << "\n";
}

void InvestigationSystem::assignDetectiveToCase() {
    int caseId, detId;
    cin >> caseId >> detId;
    Case* c = findCase(caseId);
    Detective* d = findDetective(detId);
    if (c && d) c->assignDetective(d);
}

// ---- FORENSIC EXPERT MANAGEMENT ----

void InvestigationSystem::addForensicExpert() {
    string name, contact, specialization;
    getline(cin, name);
    getline(cin, contact);
    getline(cin, specialization);
    ForensicExpert* e = new ForensicExpert(expertCounter++, name, contact, specialization);
    experts.push_back(e);
}

void InvestigationSystem::viewAllExperts() {
    if (experts.empty()) { cout << "EMPTY\n"; return; }
    for (auto e : experts)
        cout << "ID: " << e->getId()
             << " | Name: " << e->getName()
             << " | Spec: " << e->getSpecialization()
             << " | Contact: " << e->getContact() << "\n";
}

// ---- SUSPECT MANAGEMENT ----

void InvestigationSystem::addSuspect() {
    string name, description, status;
    getline(cin, name);
    getline(cin, description);
    getline(cin, status);
    Suspect* s = new Suspect(suspectCounter++, name, description, status);
    suspects.push_back(s);
}

void InvestigationSystem::viewAllSuspects() {
    if (suspects.empty()) { cout << "EMPTY\n"; return; }
    for (auto s : suspects)
        cout << "ID: " << s->getId()
             << " | Name: " << s->getName()
             << " | Status: " << s->getStatus()
             << " | Desc: " << s->getDescription() << "\n";
}

void InvestigationSystem::linkSuspectToCase() {
    int caseId, suspId;
    cin >> caseId >> suspId;
    Case* c = findCase(caseId);
    Suspect* s = findSuspect(suspId);
    if (c && s) c->addSuspect(s);
}

void InvestigationSystem::updateSuspectStatus() {
    if (suspects.empty()) return;
    int id; string newStatus;
    cin >> id;
    cin.ignore();
    getline(cin, newStatus);
    Suspect* s = findSuspect(id);
    if (s) s->setStatus(newStatus);
}

// ---- EVIDENCE MANAGEMENT ----

void InvestigationSystem::addEvidence() {
    string type, details, location;
    getline(cin, type);
    getline(cin, details);
    getline(cin, location);
    Evidence* e = new Evidence(evidenceCounter++, type, details, location);
    evidences.push_back(e);
}

void InvestigationSystem::viewAllEvidence() {
    if (evidences.empty()) { cout << "EMPTY\n"; return; }
    for (auto e : evidences)
        cout << "ID: " << e->getId()
             << " | Type: " << e->getType()
             << " | Location: " << e->getLocation()
             << " | Details: " << e->getDetails() << "\n";
}

void InvestigationSystem::linkEvidenceToCase() {
    int caseId, evId;
    cin >> caseId >> evId;
    Case* c = findCase(caseId);
    Evidence* e = findEvidence(evId);
    if (c && e) c->addEvidence(e);
}

// ---- DESTRUCTOR: free all heap memory ----
InvestigationSystem::~InvestigationSystem() {
    for (auto c : cases)      delete c;
    for (auto d : detectives) delete d;
    for (auto e : experts)    delete e;
    for (auto s : suspects)   delete s;
    for (auto e : evidences)  delete e;
}
// ---- SAVE ALL DATA TO FILE ----
void InvestigationSystem::saveData() {
    ofstream file("data.txt");
    if (!file) return;

    // Save cases counter
    file << "COUNTERS " << caseCounter << " " << detectiveCounter
         << " " << expertCounter << " " << suspectCounter
         << " " << evidenceCounter << "\n";

   // Save detectives
for (auto d : detectives)
    file << "DETECTIVE " << d->getId() << " "
         << d->getCasesSolved() << " "
         << d->getName() << "|"
         << d->getContact() << "|"
         << d->getRank() << "\n";

// Save forensic experts
for (auto e : experts)
    file << "EXPERT " << e->getId() << " "
         << e->getName() << "|"
         << e->getContact() << "|"
         << e->getSpecialization() << "\n";

    // Save suspects
for (auto s : suspects)
    file << "SUSPECT " << s->getId() << " "
         << s->getName() << "|"
         << s->getDescription() << "|"
         << s->getStatus() << "\n";

    // Save evidence
for (auto e : evidences)
    file << "EVIDENCE " << e->getId() << " "
         << e->getType() << "|"
         << e->getLocation() << "|"
         << e->getDetails() << "\n";

    // Save cases
    for (auto c : cases)
        file << "CASE " << c->getCaseId() << " "
             << c->getStatus() << "|"
             << c->getTitle() << "|"
             << c->getCrimeType() << "|"
             << c->getDate() << "\n";

    file.close();
}

// ---- LOAD ALL DATA FROM FILE ----
void InvestigationSystem::loadData() {
    ifstream file("data.txt");
    if (!file) return;  // No file yet — first run

    string line;
    while (getline(file, line)) {
        if (line.empty()) continue;
        istringstream ss(line);
        string type;
        ss >> type;

        if (type == "COUNTERS") {
            ss >> caseCounter >> detectiveCounter
               >> expertCounter >> suspectCounter >> evidenceCounter;
        }
else if (type == "DETECTIVE") {
    int id, solved;
    string rest;
    ss >> id >> solved;
    getline(ss, rest);
    rest = rest.substr(1);
    auto p1 = rest.find('|');
    auto p2 = rest.find('|', p1+1);
    string name    = rest.substr(0, p1);
    string contact = rest.substr(p1+1, p2-p1-1);
    string rank    = rest.substr(p2+1);
    detectives.push_back(new Detective(id, name, contact, rank, solved));
}
        else if (type == "EXPERT") {
    int id;
    string rest;
    ss >> id;
    getline(ss, rest);
    rest = rest.substr(1);
    auto p1 = rest.find('|');
    auto p2 = rest.find('|', p1+1);
    string name    = rest.substr(0, p1);
    string contact = rest.substr(p1+1, p2-p1-1);
    string spec    = rest.substr(p2+1);
    experts.push_back(new ForensicExpert(id, name, contact, spec));
}
        else if (type == "SUSPECT") {
    int id;
    string rest;
    ss >> id;
    getline(ss, rest);
    rest = rest.substr(1);
    auto p1 = rest.find('|');
    auto p2 = rest.find('|', p1+1);
    string name   = rest.substr(0, p1);
    string desc   = rest.substr(p1+1, p2-p1-1);
    string status = rest.substr(p2+1);
    suspects.push_back(new Suspect(id, name, desc, status));
}
        else if (type == "EVIDENCE") {
    int id;
    string rest;
    ss >> id;
    getline(ss, rest);
    rest = rest.substr(1);
    auto p1 = rest.find('|');
    auto p2 = rest.find('|', p1+1);
    string type2    = rest.substr(0, p1);
    string location = rest.substr(p1+1, p2-p1-1);
    string details  = rest.substr(p2+1);
    evidences.push_back(new Evidence(id, type2, details, location));
}
        else if (type == "CASE") {
            int id;
            string rest;
            ss >> id;
            getline(ss, rest);
            rest = rest.substr(1);
            auto p1 = rest.find('|');
            auto p2 = rest.find('|', p1+1);
            auto p3 = rest.find('|', p2+1);
            string status    = rest.substr(0, p1);
            string title     = rest.substr(p1+1, p2-p1-1);
            string crimeType = rest.substr(p2+1, p3-p2-1);
            string date      = rest.substr(p3+1);
            cases.push_back(new Case(id, title, crimeType, date, status));
        }
    }
    file.close();
}
