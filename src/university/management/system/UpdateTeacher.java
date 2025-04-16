package university.management.system;

import com.toedter.calendar.JDateChooser;

import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.ItemEvent;
import java.awt.event.ItemListener;
import java.sql.ResultSet;

public class UpdateTeacher extends JFrame implements ActionListener {

    JTextField   textAddress,textPhone,textEmail  ,textAdhar,textcourse,textbranch;
    JLabel empText;


    JButton submit,cancle;
    Choice cEMPID;

    UpdateTeacher(){
        getContentPane().setBackground(new Color(230,210,252));



        JLabel heading= new JLabel("Update Teacher Detail");
        heading.setBounds(50,10,500,50);
        heading.setFont(new Font("serif",Font.BOLD,35));
        add(heading);

        JLabel empId=new JLabel("Select Employee Id");
        empId.setBounds(50,100,200,20);
        empId.setFont(new Font("serif",Font.PLAIN,20));
        add(empId);

        cEMPID =new Choice();
        cEMPID.setBounds(250,100,200,20);
        add(cEMPID);

        try{
            conn c= new conn();
            ResultSet rs=c.statement.executeQuery("select * from teacher");
            while(rs.next()){
                cEMPID.add(rs.getString("empId"));
            }

        }catch (Exception e){
            e.printStackTrace();
        }

        JLabel name= new JLabel("Name");
        name.setBounds(50,150,100,30);
        name.setFont(new Font("serif",Font.BOLD,20));
        add(name);

        JLabel textname = new JLabel();
        textname.setBounds(200,150,150,30);
        add(textname);

        JLabel fname= new JLabel("Father's Name");
        fname.setBounds(400,150,150,30);
        fname.setFont(new Font("serif",Font.BOLD,20));
        add(fname);

         JLabel textfather =new JLabel();
        textfather.setBounds(600,150,200,30);
        add(textfather);

        JLabel empID= new JLabel("Employee ID");
        empID.setBounds(50,200,150,30);
        empID.setFont(new Font("serif",Font.BOLD,20));
        add(empID);

        empText =new JLabel();
        empText.setBounds(200,200,150,30);
        empText.setFont(new Font("serif",Font.BOLD,20));
        add(empText);

        JLabel dob=new JLabel("Date of Birth");
        dob.setBounds(400,200,200,30);
        dob.setFont(new Font("serif",Font.BOLD,20));
        add(dob);

         JLabel cdob =new JLabel();
        cdob.setBounds(600,200,150,30);
        add(cdob);

        JLabel address = new JLabel("Address");
        address.setBounds(50,250,200,30);
        address.setFont(new Font("serif",Font.BOLD,20));
        add(address);

        textAddress =new JTextField();
        textAddress.setBounds(200,250,150,30);
        add(textAddress);

        JLabel phone=new JLabel("Phone");
        phone.setBounds(400,250,200,30);
        phone.setFont(new Font("serif",Font.BOLD,20));
        add(phone);

        textPhone =new JTextField();
        textPhone.setBounds(600,250,150,30);
        add(textPhone);

        JLabel email=new JLabel("Email");
        email.setBounds(50,300,200,30);
        email.setFont(new Font("serif",Font.BOLD,20));
        add(email);

        textEmail =new JTextField();
        textEmail.setBounds(200,300,150,30);
        add(textEmail);

        JLabel M10=new JLabel("Class X (%)");
        M10.setBounds(400,300,200,30);
        M10.setFont(new Font("serif",Font.BOLD,20));
        add(M10);

        JLabel textM10 =new JLabel();
        textM10.setBounds(600,300,150,30);
        add(textM10);

        JLabel M12=new JLabel("Class XII (%)");
        M12.setBounds(50,350,200,30);
        M12.setFont(new Font("serif",Font.BOLD,20));
        add(M12);

        JLabel textM12 =new JLabel();
        textM12.setBounds(200,350,150,30);
        add(textM12);

        JLabel AdharNo =new JLabel("Adhar Number");
        AdharNo.setBounds(400,350,200,30);
        AdharNo.setFont(new Font("serif",Font.BOLD,20));
        add(AdharNo);

        textAdhar =new JTextField();
        textAdhar.setBounds(600,350,150,30);
        add(textAdhar);

        JLabel qualification =new JLabel("Qualification");
        qualification.setBounds(50,400,200,30);
        qualification.setFont(new Font("serif",Font.BOLD,20));
        add(qualification);


        textcourse =new JTextField();
        textcourse.setBounds(200,400,150,30);
        add(textcourse);

        JLabel Department =new JLabel("Department");
        Department.setBounds(400,400,200,30);
        Department.setFont(new Font("serif",Font.BOLD,20));
        add(Department);

        submit = new JButton("Update");
        submit.setBounds(250,550,120,30);
        submit.setBackground(Color.BLACK);
        submit.setForeground(Color.WHITE);
        submit.addActionListener(this);
        add(submit);

        cancle= new JButton("Cancle");
        cancle.setBounds(450,550,120,30);
        cancle.setBackground(Color.BLACK);
        cancle.setForeground(Color.WHITE);
        cancle.addActionListener(this);
        add(cancle);


        textbranch =new JTextField();
        textbranch.setBounds(600,400,150,30);
        add(textbranch);

        try {
            conn c=new conn();
            String query ="select * from teacher where empId= '"+cEMPID.getSelectedItem()+"'";
            ResultSet resultSet =c.statement.executeQuery(query);
            while (resultSet.next()) {
                textname.setText(resultSet.getString("name"));
                textfather.setText(resultSet.getString("fname"));
                cdob.setText(resultSet.getString("dob"));
                textAddress.setText(resultSet.getString("address"));
                textPhone.setText(resultSet.getString("phone"));
                textEmail.setText(resultSet.getString("email"));
                textM10.setText(resultSet.getString("class_x"));
                textM12.setText(resultSet.getString("class_xii"));
                textAdhar.setText(resultSet.getString("aadhar"));
                empText.setText(resultSet.getString("empId"));
                textcourse.setText(resultSet.getString("education"));
                textbranch.setText(resultSet.getString("department"));
            }
        }catch (Exception e){
            e.printStackTrace();
        }

        cEMPID.addItemListener(new ItemListener() {
            @Override
            public void itemStateChanged(ItemEvent e) {
                try{
                    conn c=new conn();
                    String query ="select * from teacher where empId= '"+cEMPID.getSelectedItem()+"'";
                    ResultSet resultSet =c.statement.executeQuery(query);
                    while (resultSet.next()) {
                        textname.setText(resultSet.getString("name"));
                        textfather.setText(resultSet.getString("fname"));
                        cdob.setText(resultSet.getString("dob"));
                        textAddress.setText(resultSet.getString("address"));
                        textPhone.setText(resultSet.getString("phone"));
                        textEmail.setText(resultSet.getString("email"));
                        textM10.setText(resultSet.getString("class_x"));
                        textM12.setText(resultSet.getString("class_xii"));
                        textAdhar.setText(resultSet.getString("aadhar"));
                        empText.setText(resultSet.getString("empId"));
                        textcourse.setText(resultSet.getString("education"));
                        textbranch.setText(resultSet.getString("department"));
                    }
                }catch (Exception E){
                    E.printStackTrace();
                }
            }
        });

        setSize(900,700);
        setLocation(350,50);
        setLayout(null);
        setVisible(true);

        
    }

    @Override
    public void actionPerformed(ActionEvent e) {

        if(e.getSource() == submit){
            String empid= empText.getText();
            String address= textAddress.getText();
            String phone= textPhone.getText();
            String email=textEmail.getText();
            String cousre = textcourse.getText();
            String branch= textbranch.getText();

            try{
                String Q ="update teacher set address = '"+address+"', phone = '"+phone+"', email = '"+email+"', education = '"+cousre+"',department = '"+branch+"' where empId ='"+empid+"'";
                conn c=new conn();
                c.statement.executeUpdate(Q);

                JOptionPane.showMessageDialog(null,"Details Updated");
                setVisible(false);

            }catch (Exception E){
                E.printStackTrace();
            }

        }else {
            setVisible(false);
        }
    }

    public static void main(String[] args) {
        new UpdateTeacher();
    }
}
