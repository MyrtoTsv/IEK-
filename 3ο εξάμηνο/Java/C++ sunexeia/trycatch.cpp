#include <iostream>
using namespace std;

float division(int a, int b)
{
	if(b==0)
		//to throw , gia na energopoihthei prepei na uparxei ena catch , na to kanei catch
		//to throw ousiastika se paei sto catch
		throw "Division by zero condition!";
	else
		return a/b;
}

int main()
{
	int x=50, y=0;
	float z=0;
	
	//ousiastika , prospathise (try), na kaneis ton kwdika
	try
	{
		#Otan kanei throw , den ekteleirai o upoloipos kwdikas
		#Otan paei sto throw , to cout<<z<<endl; den tha ektelestei , kai tha paei ston kwdika tou catch
		z = division(x, y);
		cout<<z<<endl;
	}
	//mesa sthn parenthesh , prepei na einia to idio type me to throw , dhladh char
	catch(const char *msg)
	{
		cerr<<"ERROR!!\n";
		cerr<<msg<<endl;
	}
	return 0;
}
