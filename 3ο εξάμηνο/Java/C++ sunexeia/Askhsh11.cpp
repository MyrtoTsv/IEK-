//Den mporw na exw duo arxeia tautoxron anoixta .Prepei na kleisw to ena prin anoiksw to allo
//getline() in C++ is a standard library function used to read an entire line of text from an input stream.
//It stores the extracted characters into a string until a delimiter character is encountered.
#include <iostream>
#include <cstdlib>
#include <fstream> 
#include <cstdlib>
using namespace std;

int main()
{
	string text, temp;
	int i =1 , n= 0;
	fstream fileRead, fileWrite; 
	
	//vazoume to input.txt se input mode(read) gia na kseroume ti exei mesa
	fileRead.open("input.txt", ios::in); 

	if(!fileRead)
	{
		cerr<<"File not found...!\n";
		exit(1);
	}
	
	//H getline() , ousiastika diavasei grammh grammh , kai meta to apothikeuei sto string.Ousiastika kanei copy paste.Auth thelw gia to clone
	//Arxika apla diavazoume to arxeio , gia na mporesoume na metrhsoume poses grammes exei meto getline
	//to n++ metraei tis grammes
	//while (!fileRead.eof()); ousiastika metra mexri na ftaseis eof , end of file
	
	do //Metrhma grammwn
	{
		getline(fileRead,temp);
		n++;
	}while (!fileRead.eof());
	
	
	fileRead.close();
	
	
	for(i=0; i<n; i++)
	{
		if (i>0)
			text += '\n';
		
		getline(fileRead, temp);
		//text.append(temp);
		text = text + temp;
	}
	fileRead.close();
	
	//Kanw open to deutero file
	
	fileWrite.open("output.txt", ios::out);
	
	if(!fileWrite)
	{
		cerr << "File is busy....\n";
		exit(1);
	}
	
	n = text.length();
	
	for(i=0; i<n; i++)
		if (text[i] == 'a' || text[i] == 'A')
			text[i] = '#';
			
	fileWrite<<text;
	fileWrite.close();
	
	cout<<"Content of file is: " <<text <<endl;
	cout<<"H Diadikasia oloklhrwthike me epituxia!\n";
	
	system("PAUSE");
	return 0;
}
