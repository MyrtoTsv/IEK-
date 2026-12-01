//Auth einai h periptwsh pou kanoume read ena arxeio
#include <iostream>
#include <fstream> //file stream , roes arxeiwn.Oi roes arxeiwn einai duo , input kai output
#include <cstdlib>
using namespace std;

int main()
{
	string temp;
	fstream fileRead; //Dhlwnw edw mia roh pou einai h eisodou kai eksodo , ifstream (eisodo) , ofstream(output), fstream (generic)
	
	fileRead.open("myText.txt", ios::in); //h open einai methodos 
	//ios : inputoutput mode, kai leei input mode
	
	//ama den uparxei to arxeio
	if(!fileRead)
	{
		cerr<<"No file present!\a The program will now exit!\n";
		exit(1);
	}
	
	//tha diavasei kathe grammh pou exeito arxeio kai tha thn apothikeush sto string
	getline(fileRead, temp);
	cout<<temp<<endl;
	//meta kleise to arxeio
	fileRead.close();
	
	system("PAUSE");
	return 0;
}
