//Auth h periptwsh einai gia write sto arxeio
#include <iostream>
#include <fstream>
#include <cstdlib>
using namespace std;

int main()
{
	string temp = "E'm fed up with C++";
	fstream fileWrite;
	
	fileWrite.open("myText.txt", ios::out); //twra exei dikaiwmata output , dld na grapseis (write)
	
	//ama den to vrei , peta to munhma
	if(!fileWrite)
	{
		cerr<<"Data file could not be created!\a The program will now exit!\n";
		exit(1);
	}
	
	//an uparxei to arxeio , katastrefei to hdh keimeno mesa sto arxeio kai vazei to diko tou
	fileWrite<<temp;

	fileWrite.close();
	
	cout<<"The length of text is: "<<temp.length()<<" keys.\n";
	
	system("PAUSE");
	return 0;
}
