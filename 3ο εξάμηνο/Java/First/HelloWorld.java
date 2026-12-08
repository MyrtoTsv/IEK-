import java.util.Scanner; //Import Scanner Class
public class HelloWorld
{
    //h leksh static sthn C/C++ pou thumatai tis teleutaies times
    //h leksh static sthn Java ,mas afhnei na thn kalesoume xwris na ftiaskoume antikeimena
    //h main den einai pia sunarthsh,einai methodos.H methodos gia na kalestei xreiazetai na exoum ftiaksei object
    public static void main(String[] args)
    {   //Dhmiourgia antikeimenou:
        //Class antikeimeno = new Constructor(kai oti theloume)
        Scanner myObj = new Scanner(System.in); //Create a Scanner object
        System.out.println("Enter username");
        //Print a message on the console
        //H System einai klash kai exei antikeimena ths out kai thn in
        //h out exei treis methodous , println,print,printf
        //System.out.println("Hello World");
        //dhlwsh metavlhths userName ws String kai  to kanoume na einai iso me to myObj.nextLine()
        String userName = myObj.nextLine(); //Read user input
        System.out.println("Username is: " + userName);//Output user input
    }
}
